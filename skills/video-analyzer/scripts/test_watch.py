"""Offline checks for the watcher CLI."""

from contextlib import redirect_stdout
import io
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from unittest.mock import patch

sys.dont_write_bytecode = True
import watch


def main():
    template = (watch.TEMPLATES / "watch-prompt.md").read_text(encoding="utf-8")
    schema = json.loads((watch.TEMPLATES / "watch-report.schema.json").read_text(encoding="utf-8"))
    for watch_pass in ("overview", "detail"):
        prompt = watch.render_prompt(template, schema, "S1", watch_pass, (0.5, 2))
        assert "{{" not in prompt and "}}" not in prompt
        assert "Source ID: S1" in prompt and f"Pass: {watch_pass}" in prompt
        assert "0.5s to 2s" in prompt and json.dumps(schema, indent=2) in prompt
        assert (watch.DETAIL_FOCUS in prompt) == (watch_pass == "detail")
    assert watch.estimate_tokens((1, 3), 5) == 2224
    assert watch.estimate_tokens((0.5, 2), 24) == 3924
    assert watch.parse_window(" 0.5-2.25 ") == (0.5, 2.25)
    for invalid in ("", "1", "1-1", "2-1", "-1-2", "0-inf", "nan-2"):
        try:
            watch.parse_window(invalid)
        except watch.argparse.ArgumentTypeError:
            continue
        raise AssertionError(f"accepted invalid window {invalid!r}")
    assert watch.report_name("S1", "detail", 12.5) == "S1_watch.detail_t012.500.json"
    assert watch.report_name("S1", "overview", 0) == "S1_watch.overview.json"

    with TemporaryDirectory() as temp:
        folder = Path(temp)
        video = folder / "sample.mp4"
        video.touch()
        out = folder / "evidence"
        argv = ["--video", str(video), "--source-id", "S1", "--out", str(out)]
        with patch.object(watch, "get_api_key", return_value=""), \
                patch.object(watch, "duration_seconds", return_value=3), \
                redirect_stdout(io.StringIO()) as stdout:
            assert watch.main(argv + ["--trim-end", "0.5"]) == 2
            manual = out / "S1_watch_manual_prompt.md"
            assert stdout.getvalue().strip() == str(manual)
            text = manual.read_text(encoding="utf-8")
            assert str(video.resolve()) in text and "gemini.google.com" in text
            assert "S1_watch.overview.json" in text and "0s to 2.5s" in text and "{{" not in text
            assert watch.main(argv + ["--pass", "detail", "--window", "0.5-1", "--window", "1-2"]) == 2
        text = manual.read_text(encoding="utf-8")
        assert text.count("````text") == 2
        assert "S1_watch.detail_t000.500.json" in text and "S1_watch.detail_t001.000.json" in text
        history = json.loads((out / "S1_watch.run.json").read_text(encoding="utf-8"))["runs"]
        assert [run["status"] for run in history] == ["manual_fallback", "manual_fallback"]
        assert [run["fps"] for run in history] == [5, 24]
    print("watch offline tests passed")


if __name__ == "__main__":
    main()
