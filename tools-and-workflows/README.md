# Tools, Linter, MCP Server & Execution Workflows

Executable CLIs, Model Context Protocol (MCP) integrations, automated quality linters, code-to-video renderers, and unit tests supporting **Prompts Book**.

## Core CLI & Quality Utilities

| Utility | Purpose |
| :--- | :--- |
| [`prompt_linter.py`](prompt_linter.py) | Audits AI video (MCSLA, camera movement, lighting, anti-slop) and Suno v6 audio prompts (`<= 950` chars, BPM/Key, metatags). |
| [`test_prompt_linter.py`](test_prompt_linter.py) | Unit test suite covering valid Veo 3, LTX-2.5, Suno v6 prompts, banned slop detection, and length audits. |
| [`test_skills_integrity.py`](test_skills_integrity.py) | Permanent CI/repo integrity guard validating all `.claude/skills/*/SKILL.md` frontmatter, `SKILLS_CATALOG.md` sync, zero broken links, and zero binary commits. |
| [`camera_preset_search.py`](camera_preset_search.py) | Interactive CLI search over optical camera movements and lens profiles. |
| [`prompt_compiler.py`](prompt_compiler.py) | Interactive CLI prompt compiler enforcing the 5-layer MCSLA framework and 7-Element audio standard. |
| [`quick-reference-cheatsheet.md`](quick-reference-cheatsheet.md) | One-page copy-paste studio cheatsheet. |
| [`master-prompt-generator.md`](master-prompt-generator.md) | Fill-in-the-blank multi-dialect video and audio templates. |

## Specialized Toolkits & Render Kits

| Toolkit Directory | Purpose |
| :--- | :--- |
| [`mcp-server/`](mcp-server/README.md) | Native Python MCP Server (`server.py`) exposing video/audio compilation and BPM-to-FPS frame math to Claude, Cursor, and Antigravity. |
| [`veo-tools/`](veo-tools/README.md) | Google Veo 3 / 3.1 Vertex AI TypeScript CLIs (`veo-generate.ts`, `veo-multi-generate.ts`) and FFmpeg assembly/loop shell scripts (`assemble-clips.sh`, `create-loop.sh`). |
| [`video-use/`](video-use/README.md) | Conversation-driven raw-footage EDL editor helpers (`transcribe.py`, `transcribe_batch.py`, `pack_transcripts.py`, `timeline_view.py`, `render.py`, `grade.py`) plus `26` unit tests under `tests/`. |
| [`hyperframes-edit-kit/`](hyperframes-edit-kit/) | Whisper word-timestamp extraction (`transcribe.py`), FFmpeg `-14 LUFS` pause tightening (`tighten.py`), branded captions (`captions.py`), and HyperFrames shot builders (`edit_kit/`). |
| [`youtube-research/`](youtube-research/YT_API_KEY_SETUP.md) | YouTube outlier/breakout analyzer (`yt.py`), Reels/TikTok extractor (`reel_fetch.py`), thumbnail downloader (`thumbs.py`), and voiceover script linter (`script_check.py`). |

> **Skill-Bundled Executables:** Additional runnable production scripts also ship inside [`../.claude/skills/ffmpeg-skill/`](../.claude/skills/ffmpeg-skill/SKILL.md) (local FFmpeg 41-tool CLI suite), [`../.claude/skills/higgsfield-faceless-video/`](../.claude/skills/higgsfield-faceless-video/SKILL.md), [`../.claude/skills/higgsfield-brandkit/`](../.claude/skills/higgsfield-brandkit/SKILL.md), [`../.claude/skills/minimax-h3-video/`](../.claude/skills/minimax-h3-video/SKILL.md), [`../.claude/skills/render-reel/`](../.claude/skills/render-reel/SKILL.md), and [`../.claude/skills/frame-capture/`](../.claude/skills/frame-capture/SKILL.md).

## Running Automated Tests

```powershell
python -m unittest discover -s tools-and-workflows -p "test_*.py" -v
python -m unittest discover -s tools-and-workflows/video-use/tests -p "test_*.py" -v
```
