# Master Agent Skills Catalog (`175` Native Skills)

Unified taxonomy of every Claude Code, Cursor, Codex, and Google Antigravity skill installed under [`.claude/skills/`](.claude/skills/) and auto-discovered via [`.agents/skills.json`](.agents/skills.json). Organized into **9 production domains** spanning directing, foundation model prompting, official vendor CLIs/MCPs, code-to-video engines, 3D/Blender/Three.js, local FFmpeg post-production, avatars, audio, and YouTube research.

## Domain Quick Index

| # | Production Domain | Skills | Best Entry Points |
| :--- | :--- | :---: | :--- |
| 1 | [1. AI Film Direction, Dramaturgy & Cinematography](#1-ai-film-direction-dramaturgy-cinematography) | **20** | `cinematic-director`, `dramaturgy-video-director`, `dramaturgy-image-keyframes` |
| 2 | [2. Foundation Video Models & Official Vendor APIs](#2-foundation-video-models-official-vendor-apis) | **17** | `video-prompting`, `veo`, `veo-multi-shot` |
| 3 | [3. Official Higgsfield AI CLI, Studio & MCP Suite](#3-official-higgsfield-ai-cli-studio-mcp-suite) | **9** | `higgsfield-generate`, `higgsfield-soul-id`, `higgsfield-faceless-video` |
| 4 | [4. Fal.ai & GenMedia Production Pipelines](#4-falai-genmedia-production-pipelines) | **18** | `fal-workflow`, `fal-media`, `fal-ai-media` |
| 5 | [5. RunComfy & ComfyUI Cloud Video Workflows](#5-runcomfy-comfyui-cloud-video-workflows) | **13** | `runcomfy-cli`, `runcomfy-ai-video-generation`, `runcomfy-wan-2-7` |
| 6 | [6. Programmatic Code-to-Video Engines (Remotion, Motion Canvas, HyperFrames, Manim)](#6-programmatic-code-to-video-engines-remotion-motion-canvas-hyperframes-manim) | **23** | `remotion-video-creation`, `remotion-motion-graphics`, `motion-canvas` |
| 7 | [7. 3D Cinema, WebGL Reels, Three.js, Spline & Blender Production](#7-3d-cinema-webgl-reels-threejs-spline-blender-production) | **34** | `render-reel`, `scroll-film`, `frame-capture` |
| 8 | [8. Local FFmpeg Studio, Raw-Footage EDL Editing, Resolve & Distribution](#8-local-ffmpeg-studio-raw-footage-edl-editing-resolve-distribution) | **19** | `ffmpeg-skill`, `video-use`, `talking-head-editor`, `edit-footage-with-code`, `color-grading`, `caption-styles` |
| 9 | [9. AI Avatars, Audio/Music Generation & YouTube Production Studio](#9-ai-avatars-audiomusic-generation-youtube-production-studio) | **22** | `heygen-avatar`, `heygen-video`, `heygen-translate` |

## 1. AI Film Direction, Dramaturgy & Cinematography

13-step AI filmmaking pipelines, Murch editing grammar, continuity bibles, storyboard keyframes, and director treatments.

| Skill | Purpose |
| :--- | :--- |
| [`cinematic-director`](.claude/skills/cinematic-director/SKILL.md) | Acts as a director and previs supervisor for film, video, and AI filmmaking. Turns scripts, prose, briefs, or existing image and video assets... |
| [`dramaturgy-video-director`](.claude/skills/dramaturgy-video-director/SKILL.md) | Use this skill whenever the user asks to create, improve, audit, or split prompts for AI video generators (Seedance, Kling, Veo, Runway, Luma,... |
| [`dramaturgy-image-keyframes`](.claude/skills/dramaturgy-image-keyframes/SKILL.md) | Image prompting skill for Nano Banana (NBP/NB2) and GPT Image 2.5 (Flare/Sunburst). Writes ready-to-use prompts with model/quality/size recomm... |
| [`narrative-film-direction`](.claude/skills/narrative-film-direction/SKILL.md) | Guides the process of directing a narrative scene using AI-generated clips — from script to shot list, master shot, coverage setup, screen dir... |
| [`character-continuity`](.claude/skills/character-continuity/SKILL.md) | Guides character and continuity consistency across the shots of an AI-generated film, so a character looks like the same person in every shot.... |
| [`storyboard-to-short-film`](.claude/skills/storyboard-to-short-film/SKILL.md) | Turn a storyboard or shot list into a finished fal short film. Preserve character and scene continuity, render each shot, assemble picture and... |
| [`cinematography`](.claude/skills/cinematography/SKILL.md) | Design cinematic image and video prompts for genmedia. Use this for shot language, camera movement, lighting, lens choices, color grade, film... |
| [`storytelling`](.claude/skills/storytelling/SKILL.md) | Plan narrative scenes and continuity for fal images and videos. Use for story development and shot design; use storyboard-to-short-film for a... |
| [`shortfilm-prompt`](.claude/skills/shortfilm-prompt/SKILL.md) | Generate cinematic AI shortfilm prompts (works with Seedance 2.0, Xiaoyunque, Sora, Kling, Jimeng, Veo) using the 5-stage structure from Mx-Sh... |
| [`image-generation`](.claude/skills/image-generation/SKILL.md) | Best practices for prompting any text-to-image model (e.g. Imagen, Gemini Image, GPT Image, DALL·E, Stable Diffusion, Flux, Ideogram, Leonardo... |
| [`character-design`](.claude/skills/character-design/SKILL.md) | Build consistent character designs and character media with genmedia. Use this for original characters, reference sheets, expression sheets, o... |
| [`character-sheet`](.claude/skills/character-sheet/SKILL.md) | Create one character turnaround or expression reference sheet in a single image. Use for front, side and back design views; scene storyboards... |
| [`commercial`](.claude/skills/commercial/SKILL.md) | Direct individual commercial product images or clips on fal. Use for product placement, reveal shots and product fidelity; use product-ad-camp... |
| [`ugc`](.claude/skills/ugc/SKILL.md) | Plan and run UGC-style creator ads and social proof videos with genmedia. Use this for direct-to-camera creator scripts, talking-head ads, pro... |
| [`marketing`](.claude/skills/marketing/SKILL.md) | Plan fal marketing asset matrices, hooks and channel variants. Use for campaign strategy; use product-ad-campaign when the deliverable is the... |
| [`branded-graphics`](.claude/skills/branded-graphics/SKILL.md) | Create finished static branded images with original logos, exact copy and verified dimensions. Use for banners, covers, ads and brand cards. |
| [`photo-editing`](.claude/skills/photo-editing/SKILL.md) | Apply deterministic image corrections, crops, resizing and composition in Python. Use for pixel edits; semantic scene changes use fal edit mod... |
| [`product-ad-campaign`](.claude/skills/product-ad-campaign/SKILL.md) | Produce a complete fal product ad campaign from a brief and product references. Deliver reviewed hero art, channel variants, short motion ads... |
| [`localize-and-repurpose`](.claude/skills/localize-and-repurpose/SKILL.md) | Localize and repurpose existing creative content with fal. Deliver translated speech, accurate subtitles and channel cuts while preserving mea... |
| [`ecommerce-product-photography`](.claude/skills/ecommerce-product-photography/SKILL.md) | Create a consistent fal e-commerce product photo set from real SKU references. Deliver verified hero, detail and lifestyle images with accurat... |

## 2. Foundation Video Models & Official Vendor APIs

Native prompting architectures, SDK integrations, and multi-shot orchestration for Veo 3/3.1, Runway Dev, Kling 3.0, Seedance 2.0/2.5, MiniMax H3, LTX-2.5, Wan 2.2, and Ovi.

| Skill | Purpose |
| :--- | :--- |
| [`video-prompting`](.claude/skills/video-prompting/SKILL.md) | Draft and refine prompts for video generation models (including text-to-video, image/keyframe-to-video, and reference-driven generation), and... |
| [`veo`](.claude/skills/veo/SKILL.md) | AI video generation using Google Veo 3 via Vertex AI. Creates short-form video content optimized for landing pages, marketing materials, and U... |
| [`veo-multi-shot`](.claude/skills/veo-multi-shot/SKILL.md) | Multi-shot video generation for marketing materials, promotional content, and brand stories. Creates multiple cohesive video clips with consis... |
| [`veo-setup`](.claude/skills/veo-setup/SKILL.md) | Configure Google Cloud project and authentication for Veo video generation. Creates or configures GCP project, enables APIs, sets up service a... |
| [`video-loop`](.claude/skills/video-loop/SKILL.md) | Create seamless infinite loops from video clips using forward-reverse-crossfade technique. Perfect for hero backgrounds, ambient loops, and an... |
| [`kling-3-prompting`](.claude/skills/kling-3-prompting/SKILL.md) | Write better prompts for Kling 3.0 AI video generation. Use when the user wants to create, write, improve, or refine prompts — text-to-video,... |
| [`seedance-prompt`](.claude/skills/seedance-prompt/SKILL.md) | Write effective prompts for Jimeng Seedance 2.0 multimodal AI video generation. Use when users want to create video prompts using text, images... |
| [`seedance-viral-hook`](.claude/skills/seedance-viral-hook/SKILL.md) | Generate scroll-stopping viral hook video prompts for Seedance 2.0 on Higgsfield. Use whenever the user wants viral content, TikTok hooks, Ins... |
| [`minimax-h3-video`](.claude/skills/minimax-h3-video/SKILL.md) | Generate MiniMax H3 videos (text-to-video, first frame, first and last frame, or image/video/audio references) through the async /v1/videos AP... |
| [`h3-cinematic-prompter`](.claude/skills/h3-cinematic-prompter/SKILL.md) | Write or revise MiniMax H3 cinematic prompt text for fal. Use for prompt-only requests, first-frame direction and prompt repair; do not submit... |
| [`runway-dev`](.claude/skills/runway-dev/SKILL.md) | Use whenever you build, modify, or debug an application integration with Runway Dev: inspect the app, connect Dev MCP when useful, find curren... |
| [`runway-dev-models`](.claude/skills/runway-dev-models/SKILL.md) | Use when adding or maintaining a direct Runway Dev model endpoint in an application, including image, video, audio, or task handling. Discover... |
| [`runway-dev-model-routers`](.claude/skills/runway-dev-model-routers/SKILL.md) | Use when an application should send image, video, or audio generation through a saved Runway Model Router configuration, or when the user asks... |
| [`runway-dev-characters`](.claude/skills/runway-dev-characters/SKILL.md) | Use when building or maintaining a Runway Characters integration, including avatar discovery or management, realtime Sessions, knowledge, and... |
| [`runway-dev-recipes`](.claude/skills/runway-dev-recipes/SKILL.md) | Use when integrating a documented Runway Dev Recipe, choosing a prebuilt multi-step image or video workflow, or maintaining an existing Recipe... |
| [`runway-dev-workflows`](.claude/skills/runway-dev-workflows/SKILL.md) | Use when connecting an application to a published Runway app Workflow through the Dev API, or when maintaining an existing Workflow invocation... |
| [`runway-dev-setup`](.claude/skills/runway-dev-setup/SKILL.md) | Use when the user installs or starts using Runway Dev, needs to sign in or create a Developer Portal account, connect Dev MCP, verify account/... |

## 3. Official Higgsfield AI CLI, Studio & MCP Suite

End-to-end Higgsfield CLI & remote MCP generation across Cinema Studio 4.0, Seedance 2.5, Soul ID training, Marketing Studio ads, Virality Predictor, Brandkit, and Faceless Video.

| Skill | Purpose |
| :--- | :--- |
| [`higgsfield-generate`](.claude/skills/higgsfield-generate/SKILL.md) | Generate images/videos/3D assets/audio via Higgsfield AI. Defaults: GPT Image 2.6 for images, animated GIFs and SVG, Seedance 2.5 for video, N... |
| [`higgsfield-soul-id`](.claude/skills/higgsfield-soul-id/SKILL.md) | Train a Soul Character — a personalized model on a person's face that Higgsfield uses for identity-faithful image and video generation. Use wh... |
| [`higgsfield-faceless-video`](.claude/skills/higgsfield-faceless-video/SKILL.md) | Create a finished faceless explainer, documentary, illustrated story or children's music video, or edit a previously created faceless video. U... |
| [`higgsfield-product-photoshoot`](.claude/skills/higgsfield-product-photoshoot/SKILL.md) | Generate brand-quality product images through Higgsfield product-photoshoot prompt enhancement on GPT Image 2 / gpt_image_2. Entry point for p... |
| [`higgsfield-youtube-thumbnail`](.claude/skills/higgsfield-youtube-thumbnail/SKILL.md) | Create high-click-through YouTube thumbnails and vertical video covers through the Higgsfield CLI. Builds a truthful information-gap concept,... |
| [`higgsfield-marketplace-cards`](.claude/skills/higgsfield-marketplace-cards/SKILL.md) | Generate marketplace product image cards through Higgsfield: compliant main image, secondary product images, and A+ style content modules. Use... |
| [`higgsfield-brandkit`](.claude/skills/higgsfield-brandkit/SKILL.md) | Create and extend complete visual brand systems through the Higgsfield CLI and bundled deterministic local tooling: palettes, SVG logo marks,... |
| [`higgsfield-websites`](.claude/skills/higgsfield-websites/SKILL.md) | Build, edit, and deploy full-stack websites, apps and games via the Higgsfield CLI (`higgsfield website …`). Each is a React 19 + TanStack Sta... |
| [`higgsfield-mcp`](.claude/skills/higgsfield-mcp/SKILL.md) | One MCP, 30+ image and video models. Use this skill when the user wants to generate images or videos via Higgsfield (Seedance 2.0, Sora 2, Veo... |

## 4. Fal.ai & GenMedia Production Pipelines

Serverless fal.ai model catalogs, workflow JSON orchestration, multi-step recipes, motion graphics, and CLI/MCP execution.

| Skill | Purpose |
| :--- | :--- |
| [`fal-workflow`](.claude/skills/fal-workflow/SKILL.md) | Author fal workflow JSON or orchestrate multi-step genmedia jobs. Use for reusable model chains, batch pipelines and frame bridging. |
| [`fal-media`](.claude/skills/fal-media/SKILL.md) | Generate or process media with connected fal MCP tools. Use for Fal model selection, schemas, pricing, uploads and job recovery; preserve an e... |
| [`fal-ai-media`](.claude/skills/fal-ai-media/SKILL.md) | Unified media generation via fal.ai MCP — image, video, and audio. Covers text-to-image (Nano Banana), text/image-to-video (Seedance, Kling, V... |
| [`fal-models-catalog`](.claude/skills/fal-models-catalog/SKILL.md) | Compare fal model families by modality and role. Use for catalog exploration; verify current availability and contracts before execution. |
| [`fal-prompting`](.claude/skills/fal-prompting/SKILL.md) | Write prompts for a selected fal model family. Use for GPT Image, Kling and Happy Horse parameter-specific prompt craft; select an endpoint be... |
| [`fal-recipes`](.claude/skills/fal-recipes/SKILL.md) | Consult fal pipeline recipes for try-on, restoration, lip sync and production techniques. Use as supporting guidance rather than a second orch... |
| [`fal-video-generation`](.claude/skills/fal-video-generation/SKILL.md) | Generate or transform a fal video clip. Use for image animation, reference video, extension, restyling or upscaling; use storyboard-to-short-f... |
| [`fal-video-production`](.claude/skills/fal-video-production/SKILL.md) | Coordinate fal short-ad production with per-shot picture, voice, music and final quality checks. Use when a finished ad with audio is requested. |
| [`fal-motion-graphics`](.claude/skills/fal-motion-graphics/SKILL.md) | Render animated titles, lower thirds, logo cards and captions over video. Use for deterministic text and logo motion with a verified local ren... |
| [`fal-shot-craft`](.claude/skills/fal-shot-craft/SKILL.md) | Write or improve one fal video shot prompt. Use for physical action, motivated cameras and continuity anchors; do not use for full film assembly. |
| [`fal-script-writer`](.claude/skills/fal-script-writer/SKILL.md) | Write timed scripts and shot tables for short films or ads. Use for story beats, voiceover budgets and continuity notes; this skill makes no m... |
| [`fal-audio-generation`](.claude/skills/fal-audio-generation/SKILL.md) | Produce fal voiceover, dubbing, speech transcription, sound effects or music. Use for audio deliverables, a pinned project voice and timing ch... |
| [`genmedia`](.claude/skills/genmedia/SKILL.md) | Run fal models from a terminal with the genmedia CLI. Use for model discovery, schemas, pricing, uploads, execution and request recovery. MCP... |
| [`genmedia-workflow`](.claude/skills/genmedia-workflow/SKILL.md) | Use the legacy genmedia-workflow entry point for local media pipelines. New workflow requests use fal-workflow; existing references remain ava... |
| [`model-routing`](.claude/skills/model-routing/SKILL.md) | Select fal models by production role when no model is named. Verify current published routing first; static endpoint lists are fallback candid... |
| [`video-compositing`](.claude/skills/video-compositing/SKILL.md) | Assemble footage, captions, graphics and audio into a rendered video. Use when the required renderer is available; check host prerequisites be... |
| [`reels-creator`](.claude/skills/reels-creator/SKILL.md) | Produce presenter-led Reels, Shorts or TikToks with fal media and timed graphics. Requires local rendering dependencies described in the produ... |
| [`fan-cam`](.claude/skills/fan-cam/SKILL.md) | Create personalized live sports broadcast fan-cam videos with genmedia. Use this for realistic spectator cutaways, stadium or arena crowd reac... |

## 5. RunComfy & ComfyUI Cloud Video Workflows

Cloud CLI routing across Wan 2.7, HappyHorse 1.0, OmniHuman/Kling lip-sync, ControlNet pose, face swap, relighting, and video inpainting/outpainting.

| Skill | Purpose |
| :--- | :--- |
| [`runcomfy-cli`](.claude/skills/runcomfy-cli/SKILL.md) | Run any model on RunComfy from the command line. The `runcomfy` CLI is one binary, one auth, hundreds of model endpoints — image generation, i... |
| [`runcomfy-ai-video-generation`](.claude/skills/runcomfy-ai-video-generation/SKILL.md) | Generate AI videos on RunComfy via the `runcomfy` CLI — a smart router across the full video-model catalog: HappyHorse 1.0 (Arena #1, native i... |
| [`runcomfy-wan-2-7`](.claude/skills/runcomfy-wan-2-7/SKILL.md) | Generate text-to-video with Wan 2.7 (Wan-AI's flagship motion model) on RunComfy. Documents Wan 2.7's strengths (multi-reference conditioning,... |
| [`runcomfy-lipsync`](.claude/skills/runcomfy-lipsync/SKILL.md) | Lip-sync a face to a specific audio track on RunComfy via the `runcomfy` CLI. Routes across ByteDance OmniHuman (audio-driven full-body avatar... |
| [`runcomfy-ai-avatar-video`](.claude/skills/runcomfy-ai-avatar-video/SKILL.md) | Create AI avatar, talking-head, and lip-sync videos on RunComfy via the `runcomfy` CLI. Routes across ByteDance OmniHuman (audio-driven full-b... |
| [`runcomfy-controlnet-pose`](.claude/skills/runcomfy-controlnet-pose/SKILL.md) | Pose-conditioned generation on RunComfy via the `runcomfy` CLI. Routes across Kling 2-6 Motion Control Pro / Standard (transfer the motion / b... |
| [`runcomfy-video-edit`](.claude/skills/runcomfy-video-edit/SKILL.md) | Edit existing video on RunComfy — this skill is a smart router that matches the user's intent to the right edit model in the RunComfy catalog.... |
| [`runcomfy-video-extend`](.claude/skills/runcomfy-video-extend/SKILL.md) | Extend or continue an existing video clip on RunComfy via the `runcomfy` CLI. Routes to Google Veo 3-1's `extend-video` and `fast/extend-video... |
| [`runcomfy-video-inpainting`](.claude/skills/runcomfy-video-inpainting/SKILL.md) | Region edits across video frames on RunComfy via the `runcomfy` CLI — remove an object that appears across many frames, clean up wires or wate... |
| [`runcomfy-video-outpainting`](.claude/skills/runcomfy-video-outpainting/SKILL.md) | Video outpainting on RunComfy via the `runcomfy` CLI — extend the spatial canvas of a video, change aspect ratio (9:16 vertical to 16:9 horizo... |
| [`runcomfy-relight`](.claude/skills/runcomfy-relight/SKILL.md) | Relight a still image — change the lighting setup, color temperature, direction, or mood — on RunComfy via the `runcomfy` CLI. Routes to Qwen... |
| [`runcomfy-face-swap`](.claude/skills/runcomfy-face-swap/SKILL.md) | Swap a face / character into video or images on RunComfy via the `runcomfy` CLI. Routes across community Wan 2-2 Animate (audio-driven charact... |
| [`runcomfy-happyhorse`](.claude/skills/runcomfy-happyhorse/SKILL.md) | Generate text-to-video with HappyHorse 1.0 on RunComfy. Documents HappyHorse 1.0's strengths (#1 on Artificial Analysis Video Arena, native 10... |

## 6. Programmatic Code-to-Video Engines (Remotion, Motion Canvas, HyperFrames, Manim)

React, TypeScript, HTML/GSAP, and Python programmatic video engines for launch films, explainers, charts, math animations, and looping covers.

| Skill | Purpose |
| :--- | :--- |
| [`remotion-video-creation`](.claude/skills/remotion-video-creation/SKILL.md) | Best practices for Remotion - Video creation in React. 29 domain-specific rules covering 3D, animations, audio, captions, charts, transitions,... |
| [`remotion-motion-graphics`](.claude/skills/remotion-motion-graphics/SKILL.md) | Create and edit professional motion graphics videos with Remotion (React-based video). Use this skill EVERY time the user wants to create a vi... |
| [`motion-canvas`](.claude/skills/motion-canvas/SKILL.md) | Motion Canvas framework reference covering project setup, core concepts (generators, signals, refs, scene hierarchy, timing, utilities), and 2... |
| [`motion-canvas-agent`](.claude/skills/motion-canvas-agent/SKILL.md) | Agent tooling for Motion Canvas — seek, screenshot, scene graph inspection, settings control, and rendering via HTTP API. Use when an agent ne... |
| [`animation-basics`](.claude/skills/animation-basics/SKILL.md) | Animation theory covering the 12 principles of animation and timing guidance. Use when designing motion, choosing easing approaches, or improv... |
| [`manim-composer`](.claude/skills/manim-composer/SKILL.md) | Trigger when: (1) User wants to create an educational/explainer video, (2) User has a vague concept they want visualized, (3) User mentions "3... |
| [`manimce-best-practices`](.claude/skills/manimce-best-practices/SKILL.md) | Trigger when: (1) User mentions "manim" or "Manim Community" or "ManimCE", (2) Code contains `from manim import *`, (3) User runs `manim` CLI... |
| [`manim-video`](.claude/skills/manim-video/SKILL.md) | Production pipeline for mathematical and technical animations using Manim Community Edition. Creates 3Blue1Brown-style explainer videos, algor... |
| [`animated-chart`](.claude/skills/animated-chart/SKILL.md) | Make a looping animated chart for LinkedIn or a newsletter in code with Claude Code. Bars that become a line, a number that counts up, a befor... |
| [`apple-launch-film`](.claude/skills/apple-launch-film/SKILL.md) | Rebuild an Apple-style Mac launch film entirely in code with Claude Code. A thin menu bar, the black notch growing into widgets one scene at a... |
| [`brand-intake`](.claude/skills/brand-intake/SKILL.md) | The setup step every other skill in this pack reads. A short interview plus 3 to 5 reference frames becomes two files in your project, brand.m... |
| [`launch-video`](.claude/skills/launch-video/SKILL.md) | Make a 30-45 second product launch video in code with Claude Code, the kind SaaS companies post on launch day. One sentence split across scene... |
| [`loop-cover`](.claude/skills/loop-cover/SKILL.md) | Turn a newsletter or blog cover into a seamless looping GIF at 896 x 640, 180 frames at 20fps. Only the one element you name moves, the loop i... |
| [`milestone-reveal`](.claude/skills/milestone-reveal/SKILL.md) | Make a 12-second looping milestone clip in code with Claude Code. Thousands of tiny points drift like a night sky, pull together into your rea... |
| [`model-showdown`](.claude/skills/model-showdown/SKILL.md) | Give the same motion brief to three AI models, keep each first try, render all three the same way and stack them into one comparison video wit... |
| [`motion-brief-writer`](.claude/skills/motion-brief-writer/SKILL.md) | Turns a rough idea for an animated graphic into a precise build brief for Claude Code, in your own brand. Asks for anything essential first (e... |
| [`motion-effects`](.claude/skills/motion-effects/SKILL.md) | Build any of 16 premium motion effects from scratch in your own brand, as one 8-second looping HTML file with window.seek(seconds) so it expor... |
| [`motion-prompt-writer`](.claude/skills/motion-prompt-writer/SKILL.md) | Write a complete 8-part Claude Motion prompt (The bar, Format, The one rule, Look, Motion, Never, Before you finish, The scene) for one short... |
| [`newsletter-promo`](.claude/skills/newsletter-promo/SKILL.md) | Turn a newsletter edition into a 12-20 second promo clip for LinkedIn, Instagram or X that drives people to read and subscribe. Hook question,... |
| [`reel-export`](.claude/skills/reel-export/SKILL.md) | Turn any horizontal or square motion video into a 1080 x 1920 Instagram Reel or TikTok that uploads cleanly. Headline and logos inside the saf... |
| [`reference-to-motion`](.claude/skills/reference-to-motion/SKILL.md) | Turn references you admire into a scene-by-scene Claude Motion prompt for your own topic and brand. Takes a video for the moves (screenshots,... |
| [`title-sequence-3d`](.claude/skills/title-sequence-3d/SKILL.md) | Make a cinematic 3D title sequence (8-15 seconds) in code with Claude Code and Three.js. A camera moves through a lit scene, such as a rainy s... |
| [`vox-explainer`](.claude/skills/vox-explainer/SKILL.md) | Make a short Vox-style documentary explainer (30-60 seconds) entirely in code with Claude Code. Torn paper, halftone texture, bold condensed t... |

## 7. 3D Cinema, WebGL Reels, Three.js, Spline & Blender Production

Deterministic 60fps Three.js product reels, scroll films, frame capture, alpha cutouts, Spline scenes, and MCP-driven Blender filmmaking pipelines.

| Skill | Purpose |
| :--- | :--- |
| [`render-reel`](.claude/skills/render-reel/SKILL.md) | Makes short "3D motion in process" product reels in three.js, where one code-built or loaded model cuts through render looks (a coral light-bo... |
| [`scroll-film`](.claude/skills/scroll-film/SKILL.md) | Builds scroll-scrubbed film sections, where scrolling plays a pre-rendered camera move, a product turning, a liquid pour or a fly-through one... |
| [`frame-capture`](.claude/skills/frame-capture/SKILL.md) | Records any web page (three.js, WebGL, canvas, GSAP, CSS animation, scroll-driven video) to a perfectly smooth 60 fps MP4 by running the page... |
| [`alpha-cutout`](.claude/skills/alpha-cutout/SKILL.md) | Turns an AI-generated (or filmed) clip of a character or product into a transparent, web-ready animation by shooting it on a flat chroma plate... |
| [`exploded-view`](.claude/skills/exploded-view/SKILL.md) | Builds interactive 3D explainers of how a machine or product works, in three.js, with a staged exploded view driven by a slider or scroll, x-r... |
| [`motion-assets`](.claude/skills/motion-assets/SKILL.md) | Plans and generates the images and video clips an animated website needs with AI image and video models, without wasting money. Covers proposi... |
| [`threejs-scene`](.claude/skills/threejs-scene/SKILL.md) | Builds real-time 3D websites in three.js from code alone, with no model files. Covers buildings and landmarks, vehicles, machines, landscapes... |
| [`cursor-rig`](.claude/skills/cursor-rig/SKILL.md) | Makes a painted or illustrated character turn its head to follow the visitor's cursor, looking like one continuous painting that moves, withou... |
| [`site-check`](.claude/skills/site-check/SKILL.md) | Verifies a 3D or animated web page in real headless browsers before anyone else sees it. Shoots every view, light state and scroll position at... |
| [`threejs-fundamentals`](.claude/skills/threejs-fundamentals/SKILL.md) | Three.js scene setup: scenes and fog, cameras, the renderer and tone mapping, the animation loop, object hierarchies, transforms, core math an... |
| [`threejs-animation`](.claude/skills/threejs-animation/SKILL.md) | Keyframe, skeletal and morph-target animation, procedural motion and clip blending, on WebGL or with WebGPU and TSL. Use when animating object... |
| [`threejs-lighting`](.claude/skills/threejs-lighting/SKILL.md) | Light types and physical units, shadow maps, HDR environment lighting, light probes, and lighting performance, on WebGL or with WebGPU and TSL... |
| [`threejs-materials`](.claude/skills/threejs-materials/SKILL.md) | Choosing and configuring three.js materials - unlit, diffuse, specular, PBR, toon, point and line materials - shared properties like blending... |
| [`threejs-geometry`](.claude/skills/threejs-geometry/SKILL.md) | Creating and shaping three.js geometry: built-in shapes, 3D text, vertex buffers and attributes, merging, instancing, batching, point clouds a... |
| [`threejs-shaders`](.claude/skills/threejs-shaders/SKILL.md) | Custom GLSL vertex and fragment shaders: uniforms, varyings, shader chunks, extending built-in materials, instanced attributes, plus the same... |
| [`threejs-postprocessing`](.claude/skills/threejs-postprocessing/SKILL.md) | Three.js post-processing: composer pass chains, built-in renderer effects, and the WebGPU/TSL node pipeline — bloom, depth of field, ambient o... |
| [`threejs-textures`](.claude/skills/threejs-textures/SKILL.md) | Three.js textures: image loading, color spaces, UV channels and transforms, texture types from canvas to HDR and KTX2, render targets, texture... |
| [`threejs-loaders`](.claude/skills/threejs-loaders/SKILL.md) | Loading three.js assets: glTF with Draco, meshopt and KTX2 compression, other model formats, textures, HDR and EXR environments, progress, cac... |
| [`threejs-asset-pipeline`](.claude/skills/threejs-asset-pipeline/SKILL.md) | Shrinking glTF assets for three.js with gltf-transform: inspect, validate and optimize commands, Draco, meshopt and quantization, KTX2, WebP a... |
| [`threejs-interaction`](.claude/skills/threejs-interaction/SKILL.md) | Picking with raycasting, camera controls, transform gizmos, drag, hover and box selection for three.js, identical under WebGL and WebGPU. Use... |
| [`threejs-performance`](.claude/skills/threejs-performance/SKILL.md) | Measuring and optimizing three.js speed: render statistics, memory counters, fewer draw calls via merging, instancing, batching and LOD, fill... |
| [`threejs-react-three-fiber`](.claude/skills/threejs-react-three-fiber/SKILL.md) | Building three.js scenes from React with React Three Fiber and drei: renderer setup, the scene graph as JSX, frame-loop, state and loading hoo... |
| [`spline`](.claude/skills/spline/SKILL.md) | Build and edit 3D scenes and 2D designs (websites, landing pages, app screens, UI) live in the Spline editor. Use when the user mentions Splin... |
| [`blender-director`](.claude/skills/blender-director/SKILL.md) | Use when starting any Blender asset task, planning a production pipeline, coordinating multiple disciplines, or matching a reference photo/con... |
| [`blender-camera-cinematography`](.claude/skills/blender-camera-cinematography/SKILL.md) | Cinematic camera work in Blender including framing, lenses, composition, camera animation, and shot language beyond basic rendering setup via... |
| [`blender-animation`](.claude/skills/blender-animation/SKILL.md) | Game-ready animation in Blender including walk/run/idle cycles, combat, mechanical animation, camera animation, constraints, Graph Editor, and... |
| [`blender-lighting`](.claude/skills/blender-lighting/SKILL.md) | Cinematic and game lighting in Blender including three-point lighting, HDRI, horror lighting, volumetrics, rim lighting, and mood-driven illum... |
| [`blender-rendering`](.claude/skills/blender-rendering/SKILL.md) | Blender rendering with Cycles and Eevee including sampling, denoising, camera setup, render passes, color management, and render optimization.... |
| [`blender-compositing`](.claude/skills/blender-compositing/SKILL.md) | Blender compositor workflows for beauty stacks, render passes, color grade, glare, and delivery outputs via MCP. |
| [`blender-vfx-fx`](.claude/skills/blender-vfx-fx/SKILL.md) | Cinematic and game VFX in Blender including smoke, fire, particles, trails, and Geometry Nodes FX setups via MCP. |
| [`blender-rigging`](.claude/skills/blender-rigging/SKILL.md) | Production rigging in Blender with armatures, IK/FK, constraints, weight painting, mechanical rigs, facial rigs, and drivers. Use before anima... |
| [`blender-lookdev`](.claude/skills/blender-lookdev/SKILL.md) | Look development loop for Blender assets combining materials, lighting, camera, and screenshot comparison until shading reads correctly via MCP. |
| [`blender-scene-assembly`](.claude/skills/blender-scene-assembly/SKILL.md) | Large scene layout in Blender with collections, linking, overrides, streaming-friendly organization, and set assembly via MCP. |
| [`blender-motion-state-inspection`](.claude/skills/blender-motion-state-inspection/SKILL.md) | Inspects Blender characters, rigs, poses, animation retargeting, ground contact, facing direction, or model-vs-motion alignment where screensh... |

## 8. Local FFmpeg Studio, Raw-Footage EDL Editing, Resolve & Distribution

42 local FFmpeg CLI operations, raw-footage understanding, transcript-driven rough cuts, deterministic EDL assembly, automated talking-head editors, B-roll canvas generators, 3D-LUT/ACES color grading, optical effects/transitions, sidechain audio ducking, 17 styled caption presets, VideoDB capture, and native short-form publishing.

| Skill | Purpose |
| :--- | :--- |
| [`ffmpeg-skill`](.claude/skills/ffmpeg-skill/SKILL.md) | Edit video and audio with local FFmpeg: cut, join, reframe, speed, captions, overlays, silence removal, sync, loudness, HDR to SDR, platform exports and checks. |
| [`video-use`](.claude/skills/video-use/SKILL.md) | Edit any video by conversation. Transcribe, cut, color grade, generate overlay animations, burn subtitles — for talking heads, montages, tutorials, travel, interviews. |
| [`video-editing`](.claude/skills/video-editing/SKILL.md) | AI-assisted video editing workflows for cutting, structuring, and augmenting real footage. Covers the full pipeline from raw capture through FFmpeg, Remotion, ElevenLabs, fal.ai, and Descript/CapCut. |
| [`video-understanding`](.claude/skills/video-understanding/SKILL.md) | Turn a raw video file into full AI understanding via timestamped frames + SRT transcript (`ffmpeg` + `parakeet`/`whisper.cpp`) and produce structured `understanding.md`. |
| [`talking-head-editor`](.claude/skills/talking-head-editor/SKILL.md) | Turn raw talking-head footage into a finished video: tight cuts without clipping words, studio-clean voice, punch-in reframing, word-timed captions, and HyperFrames motion graphics. |
| [`edit-footage-with-code`](.claude/skills/edit-footage-with-code/SKILL.md) | Edit raw talking heads, podcasts, vlogs, or courses from text + audio: remove dead air/retakes, output reviewable edit lists, sync graphics on spoken words, and score cuts. |
| [`talking-head-b-roll`](.claude/skills/talking-head-b-roll/SKILL.md) | Transcribe a talking-head video with word timings, render data-driven JavaScript canvas B-roll graphics synced to speech, and export finished MP4 plus alpha B-roll layer. |
| [`video-short`](.claude/skills/video-short/SKILL.md) | Turn a raw talking-head recording into a finished `1080x1920` Short, Reel, or TikTok with `edit.md` pacing, B-roll, motion graphics, captions, music, and a frame-by-frame review page. |
| [`boring-tools`](.claude/skills/boring-tools/SKILL.md) | Edit raw takes as plain-text cut lists (`ffmpeg` + `whisper` + Python) where every cut, caption, crop, and landscape/vertical re-render is deterministic and diffable. |
| [`video-editing-skill`](.claude/skills/video-editing-skill/SKILL.md) | Execute deterministic video edits from a typed JSON edit request (trim, cut, concat with transitions, speed change, fit/fill/resize, still overlay) with exact source-to-timeline provenance via `ffmpeg-skill`. |
| [`color-grading`](.claude/skills/color-grading/SKILL.md) | Deterministic colour grading execution: HDR (PQ/HLG) to SDR BT.709 tone mapping, `.cube` 3D LUTs, BT.709/BT.2020 tag rewrites, primary correction, camera matching, and OCIO/ACES transforms. |
| [`audio-ducking`](.claude/skills/audio-ducking/SKILL.md) | Mix voice over music so every word stays clear: level targets, envelope/sidechain ducking without pumping, and platform loudness mastering (`ffmpeg` + stdlib Python). |
| [`video-sound`](.claude/skills/video-sound/SKILL.md) | Sound design and audio finishing for raw footage, HyperFrames, and Remotion: dialogue pacing, frame-accurate SFX cue sheets, beat-aligned music beds, LUFS/true-peak grading, and mix audits. |
| [`footage-effects`](.claude/skills/footage-effects/SKILL.md) | Eight tested visual effects for real footage as `ffmpeg` filter chains, HyperFrames, and Remotion equivalents: glow/bloom, film halation, CRT scanlines, glitch, chromatic aberration, halftone, zoom blur, and wave distortion. |
| [`transition-craft`](.claude/skills/transition-craft/SKILL.md) | Six beat-synced mathematical transitions (`photo collage`, `Droste recursive zoom`, `tile-flip mosaic`, `bokeh`, `3D photo cloud`, `camera-shake distort cut`) for HyperFrames, Remotion, and FFmpeg. |
| [`caption-styling`](.claude/skills/caption-styling/SKILL.md) | Style, time, and place subtitles for silent phone viewing: Netflix/BBC reading speed rules, contrast ratios, platform `9:16` safe zones, SRT/VTT validator, and `libass` burn-in recipes. |
| [`caption-styles`](.claude/skills/caption-styles/SKILL.md) | Seventeen animated caption presets (Hormozi/MrBeast active-word pop, karaoke fill, sliding pill, frosted glass, neon, tilted cards) calibrated to `1-2` frames before speech for HyperFrames/Remotion. |
| [`videodb`](.claude/skills/videodb/SKILL.md) | Ingest, index, search, edit, and monitor video and audio with the VideoDB Python SDK — upload from files, URLs, or RTSP feeds, build spoken and scene indexes with timestamped search and playable clips. |
| [`short-video-distribution`](.claude/skills/short-video-distribution/SKILL.md) | Ship a finished vertical video to TikTok, YouTube Shorts, and Instagram Reels. Checks the file against each platform's limits, writes native captions, titles, tags, and cover text. |

## 9. AI Avatars, Audio/Music Generation & YouTube Production Studio

HeyGen presenter video/dubbing, Suno v6 mastery, ElevenLabs music/SFX/TTS, channel outlier analytics, hook rubrics, viral scripts, and HyperFrames edit compilation.

| Skill | Purpose |
| :--- | :--- |
| [`heygen-avatar`](.claude/skills/heygen-avatar/SKILL.md) | Create a persistent HeyGen avatar — a reusable face + voice identity for the agent, the user, or any named character — powered by HeyGen Avata... |
| [`heygen-video`](.claude/skills/heygen-video/SKILL.md) | Generate HeyGen presenter videos via the v3 Video Agent pipeline — handles Frame Check (aspect ratio correction), prompt engineering, avatar r... |
| [`heygen-translate`](.claude/skills/heygen-translate/SKILL.md) | Translate and dub a video into another language with voice cloning and lip-sync, powered by HeyGen Video Translation. The presenter keeps thei... |
| [`suno-engineer`](.claude/skills/suno-engineer/SKILL.md) | Constructs technical Suno style prompts for the current model family (v6, v6-wild, v6-mini), selects models and generation settings, and optim... |
| [`lyric-writer`](.claude/skills/lyric-writer/SKILL.md) | Writes or reviews lyrics with professional prosody, rhyme craft, and quality checks. Use when writing new lyrics, revising existing lyrics, or... |
| [`pronunciation-specialist`](.claude/skills/pronunciation-specialist/SKILL.md) | Scans lyrics for pronunciation risks and prevents Suno mispronunciations. Use when writing lyrics with proper nouns, technical terms, homograp... |
| [`elevenlabs-music`](.claude/skills/elevenlabs-music/SKILL.md) | Generate music using ElevenLabs Music API. Use when creating instrumental tracks, songs with lyrics, background music, jingles, or any AI-gene... |
| [`elevenlabs-sound-effects`](.claude/skills/elevenlabs-sound-effects/SKILL.md) | Generate sound effects from text descriptions using ElevenLabs. Use when creating sound effects, generating audio textures, producing ambient... |
| [`elevenlabs-tts`](.claude/skills/elevenlabs-tts/SKILL.md) | Convert text to speech using ElevenLabs voice AI. Use when generating audio from text, creating voiceovers, building voice apps, or synthesizi... |
| [`about-me`](.claude/skills/about-me/SKILL.md) | Interview the creator and write or refresh their "About Me" context files (youtube-studio/brand/about_me/who_i_am.md, how_you_work.md, voice.m... |
| [`bullseye`](.claude/skills/bullseye/SKILL.md) | Build the creator's audience bullseye - five rings from their exact niche (center) out to the broadest audience - and set their content mix pe... |
| [`design-system`](.claude/skills/design-system/SKILL.md) | Grill the creator until they have their own visual system for videos and thumbnails - colors, fonts, text style, captions, sound rules, editin... |
| [`research`](.claude/skills/research/SKILL.md) | Save YouTube videos to the creator's ideas table (in Canva if connected, or youtube-studio/research/ideas_table.md). One row per video with ti... |
| [`analyse`](.claude/skills/analyse/SKILL.md) | Full research breakdown of one YouTube video saved as its own structured doc (cover banner, executive summary, timestamped breakdown table, su... |
| [`channel-analysis`](.claude/skills/channel-analysis/SKILL.md) | Deep-analyze a whole YouTube channel (your own or a competitor's) over a date range and produce a visual report of the best topics, hooks, for... |
| [`outlier-pulse`](.claude/skills/outlier-pulse/SKILL.md) | Give the creator a daily ranked list of competitor videos that are beating their channel's average (outliers), so they never have to scroll fo... |
| [`breakout-detector`](.claude/skills/breakout-detector/SKILL.md) | Find the exact video where a creator broke out (a sudden spike after a flat stretch), then reverse-engineer what changed in topic, hook, forma... |
| [`study`](.claude/skills/study/SKILL.md) | Study a batch of reels, TikToks or YouTube videos - extract the exact script, on-screen text, hook, structure and idea, find what worked, and... |
| [`video-breakdown`](.claude/skills/video-breakdown/SKILL.md) | Analyze a reference YouTube video or Short (why it went viral, its hook, pacing, b-roll, sound effects) by watching it fully, not just the tra... |
| [`hook-machine`](.claude/skills/hook-machine/SKILL.md) | Build and use a data-backed hook rubric - extract real hooks from winning videos (your channel or a competitor's), turn their patterns into 15... |
| [`script`](.claude/skills/script/SKILL.md) | Write, rewrite or punch up a YouTube or reel script so it sounds like the creator (human, honest, engaging) and follows the patterns that make... |
| [`edit`](.claude/skills/edit/SKILL.md) | Edit a long YouTube video (or a reel) in code from the creator's voiceover - word screens, website and app screens with markers, b-roll, GIFs... |
