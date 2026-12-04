# Inspection toolkit

Tested recipes for stages 01, 02 and 05. They assume `ffmpeg`/`ffprobe` are on PATH. They were checked with FFmpeg 9.1, and the filters they use have been in FFmpeg for many years. If the host has other tools, use the equivalent and record what you used. Commands use POSIX shell syntax. The `ffmpeg`/`ffprobe` parts also run in PowerShell. Replace the `grep`/`sed` filters with `Select-String`.

Write all output to the builder work folder (see [SKILL.md](../SKILL.md#inputs-and-outputs)), never next to the original sources.

## Viewing cost

Viewing images is where this skill spends most of its tokens. An image costs roughly `width × height / 750` tokens, and hosts usually downscale anything with a long edge over about 1568 px. A full 1080×1920 frame costs about 1.8k tokens. A tiled sheet of twelve 320 px tiles costs about 0.9k. So:

- Look at **sheets**, not loose frames. Bursts and shots are tiled into one image.
- Use `S` below as the viewing scale. It works for landscape and portrait sources:
  `scale=320:320:force_original_aspect_ratio=decrease`
- View a single frame with a long edge of 640 px or less. Use full resolution only on a **crop**, for typography, colour or texture detail.
- Keep logs quiet: use `-loglevel error`, or filter the output as shown. Never print raw ffmpeg logs. Write transcripts to a file and read only the time ranges you need.

## File naming

Name every extracted file with the source ID and its source time in seconds, zero-padded to three integer digits and three decimals:

- Single frame: `S1_t012.345.jpg`. Crop: `S1_crop_t012.345.jpg`.
- Burst sheet: `S1_burst_t012.345.jpg`. With `fps=N`, tile *n* (counted from 1, left to right, then top to bottom) is at about `start + (n-1)/N`.
- Shot sheets: `S1_shots_01.jpg`, … Tile *k* is the first frame of shot *k*, in the order of the cut list.
- Overview sheet: `S1_sheet.jpg`. Record its fps and grid in the evidence index, because a tile's time is `tile_index / fps`.
- Clip: `S1_clip_t012.345.mp4`

## Recipes

Metadata (duration, size, fps, streams):

```sh
ffprobe -v error -show_entries format=duration:stream=index,codec_type,codec_name,width,height,r_frame_rate,avg_frame_rate,nb_frames,sample_rate,channels -of json IN.mp4
```

If `r_frame_rate` and `avg_frame_rate` differ, the source may be variable frame rate. In that case, work in seconds, not frame numbers.

Overview sheet (overall structure in one image). Choose `fps` so the sheet covers the whole duration. For example, a 4x4 grid of a 32 s video needs `fps=0.5`:

```sh
ffmpeg -hide_banner -loglevel error -i IN.mp4 -vf "fps=0.5,scale=320:320:force_original_aspect_ratio=decrease,tile=4x4" -frames:v 1 -q:v 3 S1_sheet.jpg
```

Cut detection (prints the time of each cut, as text with no image cost):

```sh
ffmpeg -hide_banner -i IN.mp4 -an -vf "select='gt(scene,0.3)',showinfo" -f null - 2>&1 | grep -o "pts_time:[0-9.]*"
```

Start with a threshold of `0.3`. Use `0.15`–`0.2` for soft cuts and dissolves. Flashes and fast motion cause false cuts, so check doubtful cuts with a burst sheet. Another option is `-vf "scdet=threshold=10"` and grepping `lavfi.scd.time`.

Shot sheets (the first frame of each shot, 12 per sheet; more shots produce more sheets). Use the same threshold as for cut detection:

```sh
ffmpeg -hide_banner -loglevel error -i IN.mp4 -vf "select='eq(n,0)+gt(scene,0.3)',scale=320:320:force_original_aspect_ratio=decrease,tile=4x3" -fps_mode vfr -q:v 3 S1_shots_%02d.jpg
```

Burst sheet (a short, dense sequence in one image, for timing, easing and overshoot):

```sh
ffmpeg -hide_banner -loglevel error -ss 12.345 -i IN.mp4 -t 1 -vf "fps=12,scale=320:320:force_original_aspect_ratio=decrease,tile=4x3" -frames:v 1 -q:v 3 S1_burst_t012.345.jpg
```

Single frame at a source time, at viewing size (an `-ss` placed before `-i` is frame-accurate when decoding):

```sh
ffmpeg -hide_banner -loglevel error -ss 12.345 -i IN.mp4 -frames:v 1 -vf "scale=640:640:force_original_aspect_ratio=decrease" -q:v 3 S1_t012.345.jpg
```

Full-resolution crop (`crop=w:h:x:y`). The example takes the middle half of the frame's width and a quarter of its height, starting one eighth of the way down:

```sh
ffmpeg -hide_banner -loglevel error -ss 12.345 -i IN.mp4 -frames:v 1 -vf "crop=iw/2:ih/4:iw/4:ih/8" -q:v 2 S1_crop_t012.345.jpg
```

Side-by-side comparison (reference on the left, output on the right, in one image; used in stage 05):

```sh
ffmpeg -hide_banner -loglevel error -i REF.jpg -i OUT.jpg -filter_complex "[0]scale=-2:480[a];[1]scale=-2:480[b];[a][b]hstack" -q:v 3 V-01_cmp.jpg
```

Short clip (for playback review or bundled evidence, if reuse is permitted):

```sh
ffmpeg -hide_banner -loglevel error -ss 12.345 -i IN.mp4 -t 2 -c:v libx264 -crf 18 -c:a aac S1_clip_t012.345.mp4
```

Loudness summary (integrated LUFS, loudness range, sample peak):

```sh
ffmpeg -hide_banner -nostats -i IN.mp4 -vn -af ebur128=peak=true -f null - 2>&1 | sed -n '/Summary/,$p' | grep -E "I:|LRA:|Peak:"
```

Silences and pauses (beat structure, intentional silence):

```sh
ffmpeg -hide_banner -nostats -i IN.mp4 -vn -af silencedetect=noise=-40dB:d=0.3 -f null - 2>&1 | grep -oE "silence_(start|end): [0-9.]+"
```

## Viewing budget

Gather all text data first (metadata, cut list, silences, loudness), because text is cheap. Then view images in passes, and expand only where a rule is still uncertain:

1. **Overview:** 1 overview sheet.
2. **Shots:** 1–2 shot sheets.
3. **Motion:** up to 5 burst sheets, only for characteristic motions and transitions, at 8–12 fps over 1.5 s or less.
4. **Detail:** up to 5 crops or single frames, for typography, colour or texture.

Default ceiling: about 13 images per source (roughly 10k tokens) before the first draft of the style spec. Go beyond it only for a specific rule with low confidence, and record why in `notes.md`. Single frames give motion hypotheses only. Confirm them with a burst sheet or with clip playback before calling them observed.
