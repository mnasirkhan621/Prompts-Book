# Video-Use: Conversation-Driven Raw-Footage Editor & EDL Helpers

Upstream MIT integration from [`browser-use/video-use`](https://github.com/browser-use/video-use) (*Copyright (c) 2026 Browser Use*).
Paired with native agent skills [`.claude/skills/video-use/SKILL.md`](../../.claude/skills/video-use/SKILL.md) and [`.claude/skills/manim-video/SKILL.md`](../../.claude/skills/manim-video/SKILL.md).

## Helper Scripts (`helpers/`)

| Script | Role |
| :--- | :--- |
| [`helpers/transcribe.py`](helpers/transcribe.py) | Transcribes a single video with ElevenLabs Scribe (`16kHz` mono audio extraction, word-level timestamps, speaker diarization, audio events) and caches JSON under `<edit_dir>/transcripts/`. |
| [`helpers/transcribe_batch.py`](helpers/transcribe_batch.py) | Batch-transcribes all videos in a directory using 4 parallel workers into `<videos_dir>/edit/transcripts/<name>.json`. |
| [`helpers/pack_transcripts.py`](helpers/pack_transcripts.py) | Packs `transcripts/*.json` into phrase-level `takes_packed.md`, splitting on pauses `>= 0.5s` or speaker changes. |
| [`helpers/timeline_view.py`](helpers/timeline_view.py) | Generates an on-demand filmstrip + audio waveform inspection PNG for `[start, end]` cut boundary audits. |
| [`helpers/render.py`](helpers/render.py) | Audio-first EDL renderer: per-segment extract with color grade + `30ms` audio fades, lossless concat to `base.mp4`, PTS-shifted overlays, and burned-in captions applied LAST (`--build-subtitles` / `--preview`). |
| [`helpers/grade.py`](helpers/grade.py) | FFmpeg filter-chain color grader supporting named presets (`warm_cinematic`, `neutral_punch`, etc.), auto-grade, and custom `--filter` chains. |

## Prerequisites & Setup

See [`install.md`](install.md) and [`pyproject.toml`](pyproject.toml) (`requires-python >= 3.10`, core dependencies: `requests`, `librosa`, `matplotlib`, `pillow`, `numpy`; optional Manim extra: `manim`).
Requires `ffmpeg` and `ffprobe` on `PATH`, plus an `ELEVENLABS_API_KEY` set in the environment or inside a local untracked `.env` (see [`.env.example`](.env.example); never commit `.env` or raw media files).

## Automated Unit Tests (`tests/`)

```powershell
python -m unittest discover -s tools-and-workflows/video-use/tests -p "test_*.py" -v
```

Includes unit tests for caption chunking & master SRT offset generation (`test_render_captions.py`), FPS normalization & first-source probing (`test_render_fps.py`), and portrait rotation side-data detection (`test_render_orientation.py`).
