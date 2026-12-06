"""Run the Gemini video watcher or prepare its manual prompt."""

import argparse
from datetime import datetime, timezone
from decimal import Decimal
import json
import math
import os
from pathlib import Path
import re
import subprocess
import sys
import time


TEMPLATES = Path(__file__).resolve().parent.parent / "assets" / "templates"
MODELS = ("gemini-3.8-flash", "gemini-3.7-flash", "gemini-3.6-flash")
MEDIA_RESOLUTION = "MEDIA_RESOLUTION_LOW"
DETAIL_FOCUS = (
    "Describe motion frame by frame in fine detail, including timing, easing, "
    "overshoot, loops, and camera motion."
)


class ArgumentParser(argparse.ArgumentParser):
    def error(self, message):
        self.print_usage(sys.stderr)
        self.exit(1, f"{self.prog}: error: {message}\n")


def parse_window(value):
    try:
        start, end = map(float, value.split("-"))
        if 0 <= start < end < math.inf:
            return start, end
    except ValueError:
        pass
    raise argparse.ArgumentTypeError(f"expected START-END with 0 <= START < END: {value}")


def duration_seconds(video):
    try:
        result = subprocess.run(
            ["ffprobe", "-v", "error", "-protocol_whitelist", "file",
             "-show_entries", "format=duration", "-of", "csv=p=0", str(video)],
            check=True, capture_output=True, text=True, encoding="utf-8", errors="replace",
        )
        duration = float(result.stdout.strip())
    except subprocess.CalledProcessError as exc:
        raise ValueError(f"ffprobe failed: {exc.stderr.strip() or exc.returncode}") from exc
    except OSError as exc:
        raise ValueError(f"could not run ffprobe: {exc}") from exc
    except ValueError:
        duration = 0
    if not 0 < duration < math.inf:
        raise ValueError("ffprobe did not return a positive video duration")
    return duration


def seconds(value):
    return format(Decimal(str(value)).normalize(), "f")


def render_prompt(template, schema, source_id, watch_pass, window):
    values = {
        "SOURCE_ID": source_id, "PASS": watch_pass,
        "START": seconds(window[0]), "END": seconds(window[1]),
        "SCHEMA": json.dumps(schema, indent=2, ensure_ascii=False),
        "DETAIL_FOCUS": DETAIL_FOCUS if watch_pass == "detail" else "",
    }
    return re.sub(r"\{\{([A-Z_]+)\}\}", lambda match: values[match[1]], template)


def estimate_tokens(window, fps):
    length = window[1] - window[0]
    return round(length * (fps * 66 + 32) + 1500)


def report_name(source_id, watch_pass, start):
    suffix = "overview" if watch_pass == "overview" else f"detail_t{start:07.3f}"
    return f"{source_id}_watch.{suffix}.json"


def get_api_key():
    key = os.environ.get("GEMINI_API_KEY", "").strip()
    if key or os.name != "nt":
        return key
    import winreg

    try:
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, "Environment") as env:
            value, _ = winreg.QueryValueEx(env, "GEMINI_API_KEY")
        return value.strip() if isinstance(value, str) else ""
    except OSError:
        return ""


def generate_report(client, contents, config, models, required, errors, attempts, window):
    for model in models:
        for _ in range(2):
            attempt = {"window": window, "model": model}
            attempts.append(attempt)
            try:
                response = client.models.generate_content(model=model, contents=contents, config=config)
            except errors.APIError as exc:
                attempt["error"] = f"HTTP {exc.code}"
                if exc.code in (429, 503, 404):
                    break
                raise
            usage = response.usage_metadata
            if usage is not None:
                fields = ("prompt_token_count", "candidates_token_count",
                          "thoughts_token_count", "total_token_count")
                attempt["usage"] = {field: getattr(usage, field) for field in fields}
            try:
                report = json.loads(response.text or "")
                if isinstance(report, dict) and required <= report.keys():
                    json.dumps(report, allow_nan=False)
                    return model, report
            except ValueError:
                pass
            attempt["error"] = "Invalid JSON or missing required report keys"
    return None, None


def watch_with_gemini(video, fps, jobs, schema, models, run):
    key = get_api_key()
    if not key:
        run["error"] = "GEMINI_API_KEY is unavailable"
        return None
    try:
        from google import genai
        from google.genai import errors, types
    except ImportError:
        run["error"] = "Could not import google-genai"
        return None

    config = types.GenerateContentConfig(
        media_resolution=types.MediaResolution.MEDIA_RESOLUTION_LOW,
        response_mime_type="application/json", response_json_schema=schema,
        thinking_config=types.ThinkingConfig(thinking_level=types.ThinkingLevel.LOW),
    )
    reports = []
    try:
        with genai.Client(api_key=key, vertexai=False) as client:
            uploaded = client.files.upload(file=video)
            try:
                ready = uploaded
                deadline = time.monotonic() + 300
                while ready.state != types.FileState.ACTIVE:
                    if ready.state == types.FileState.FAILED or time.monotonic() >= deadline:
                        run["error"] = "Gemini file processing failed or timed out"
                        return None
                    time.sleep(1)
                    ready = client.files.get(name=uploaded.name)
                file_data = types.FileData(file_uri=ready.uri, mime_type=ready.mime_type)
                for window, _, prompt in jobs:
                    clip = types.Part(file_data=file_data, video_metadata=types.VideoMetadata(
                        fps=fps, start_offset=seconds(window[0]) + "s",
                        end_offset=seconds(window[1]) + "s",
                    ))
                    model, report = generate_report(
                        client, [clip, prompt], config, models, set(schema["required"]),
                        errors, run["models_tried"], window,
                    )
                    if model is None:
                        run["error"] = "No model returned a valid report for the window"
                        return None
                    run["model_used"].append({"window": window, "model": model})
                    reports.append(report)
            finally:
                try:
                    client.files.delete(name=uploaded.name)
                except Exception as exc:
                    run["cleanup_error"] = type(exc).__name__
                    print("Gemini file deletion failed", file=sys.stderr)
    except Exception as exc:
        # SDK exception details can include request data.
        run["error"] = f"HTTP {exc.code}" if isinstance(exc, errors.APIError) else type(exc).__name__
        return None
    return reports


def write_json(path, value):
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def main(argv=None):
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--video", type=Path, required=True)
    parser.add_argument("--source-id", required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--pass", dest="watch_pass", choices=("overview", "detail"), default="overview")
    parser.add_argument("--window", type=parse_window, action="append")
    parser.add_argument("--fps", type=float)
    parser.add_argument("--trim-end", type=float, default=0)
    parser.add_argument("--model", default=MODELS[0])
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args(argv)
    sid, watch_pass = args.source_id, args.watch_pass
    if not sid.strip() or re.search(r'[<>:"/\\|?*\x00-\x1f]', sid):
        parser.error("--source-id must be a valid filename prefix")
    if watch_pass == "detail" and not args.window:
        parser.error("--pass detail requires at least one --window")
    fps = args.fps if args.fps is not None else (5 if watch_pass == "overview" else 24)
    if not 0 < fps <= 24 or not 0 <= args.trim_end < math.inf or not args.model.strip():
        parser.error("expected 0 < fps <= 24, a finite nonnegative trim-end, and a nonempty model")
    try:
        video = args.video.resolve()
        if not video.is_file():
            raise ValueError(f"video does not exist: {video}")
        duration = duration_seconds(video)
        end = float(Decimal(str(duration)) - Decimal(str(args.trim_end)))
        windows = [(0, end)] if watch_pass == "overview" else args.window
        if any(not start < end <= duration for start, end in windows):
            raise ValueError(f"windows must have positive length and fit within {seconds(duration)}s")
        template = (TEMPLATES / "watch-prompt.md").read_text(encoding="utf-8")
        schema = json.loads((TEMPLATES / "watch-report.schema.json").read_text(encoding="utf-8"))
        names = [report_name(sid, watch_pass, start) for start, _ in windows]
        if len(set(names)) != len(names):
            raise ValueError("detail window starts must produce distinct filenames at millisecond precision")
        jobs = [(window, name, render_prompt(template, schema, sid, watch_pass, window))
                for window, name in zip(windows, names)]
        if args.dry_run:
            for window, name, prompt in jobs:
                print(f"{name}: estimated input tokens {estimate_tokens(window, fps):,}\n{prompt}")
            return 0

        args.out.mkdir(parents=True, exist_ok=True)
        log = args.out / f"{sid}_watch.run.json"
        history = json.loads(log.read_text(encoding="utf-8")) if log.exists() else {"runs": []}
        if not isinstance(history, dict) or not isinstance(history.get("runs"), list):
            raise ValueError(f"expected a runs list in {log}")
        run = {
            "timestamp": datetime.now(timezone.utc).isoformat(), "video": str(video),
            "pass": watch_pass, "windows": windows, "fps": fps, "media_resolution": MEDIA_RESOLUTION,
            "model_used": [], "models_tried": [],
        }
        models = tuple(dict.fromkeys((args.model, *MODELS)))
        reports = watch_with_gemini(video, fps, jobs, schema, models, run)
        if reports is None:
            manual = args.out / f"{sid}_watch_manual_prompt.md"
            intro = f"Attach the video file `{video}` in the Gemini app or at gemini.google.com.\n\n"
            sections = [f"Paste the prompt below, then copy the JSON reply back and save it as "
                        f"`{name}`.\n\n````text\n{prompt.rstrip()}\n````\n"
                        for _, name, prompt in jobs]
            manual.write_text(intro + "\n".join(sections), encoding="utf-8")
        else:
            for name, report in zip(names, reports):
                write_json(args.out / name, report)
        run["status"] = "manual_fallback" if reports is None else "success"
        history["runs"].append(run)
        write_json(log, history)
        if reports is None:
            print(manual)
            return 2
        return 0
    except (OSError, ValueError) as exc:
        print(f"watch.py: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
