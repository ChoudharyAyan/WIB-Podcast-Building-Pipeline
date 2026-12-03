# Tools and Claude skills we use

One page. Free and open-source only; Ayan's Claude and Codex plans are assumed paid.

## In use

| Stage | Tool | What it does for us |
|---|---|---|
| Record | OBS Studio | Screen plus webcam bubble, 2560×1600 at 30 fps |
| Record | Pixel as webcam, OpenMTP | Face camera (4K on the phone for conversation episodes) and file transfer |
| Boards | Excalidraw (headless, `gen.py`) | Agent workflow boards with mascots |
| Transcribe | mlx-whisper | Word-level transcripts on the Mac |
| Cut | auto-editor, `wib cutlist` | Silence and filler removal from the agent's cut plan |
| Edit | OpenTimelineIO, ffmpeg | Frame-exact timeline, renders, loudness, reels |
| Edit (fallback) | DaVinci Resolve free | Opens the `.otio` if a manual look is ever needed |
| Motion | Remotion | Explainer reels and animated cards (rendered locally on the Mac) |
| Motion | Hyperframes via the `brag` skill | HTML-to-video launch clips and intro stings |
| Visuals | `dataviz` skill | Charts that match across light and dark |
| Share | Claude artifacts | Shoot guides, reports, diagrams Ayan can open on any device |
| Pipeline | `wib` CLI, skills `episode`, `stage`, `cut`, `reels` | One command per stage, same for Claude and Codex |

## Worth adding (picked from Ayan's reel inventory)

| Tool | Why it helps the podcast | Cost |
|---|---|---|
| [Remotion motion-graphics skill](https://github.com/haidrrrry/claude-remotion-skill) | Already used on the Ep02 caching reel; make it the default for every explainer and card so motion looks consistent | Free |
| [OpenMontage](https://github.com/OpenMontageInc/OpenMontage) | Open-source agentic video production. Try its pipelines for B-roll and short-form drafts next to `wib reels` | Free, AGPL |
| [Agent Reach](https://github.com/Panniantong/Agent-Reach) with yt-dlp and Jina Reader | Research for scripts: read pages, YouTube transcripts and GitHub in one setup | Free |
| [CLI-Anything](https://github.com/HKUDS/CLI-Anything) | Lets Claude or Codex drive desktop apps (OBS, Resolve) from the command line instead of clicking | Free |
| Playwright | Records clean, scripted screen demos of web agents for B-roll, no mouse jitter | Free, already in the toolchain |
| GSAP or Anime.js | Animation libraries inside Hyperframes or HTML cards for smoother text and chart moves | Free |
| Hook and script-audit prompts (a Claude project or skill) | Check each reel hook and the episode script for hook, problem, solution, proof and call to action before the shoot | Free, we write the prompt |

For the consultants episode itself, good on-screen demo material: [n8n](https://github.com/n8n-io/n8n) (self-hosted) for workflow agents, [Firecrawl](https://github.com/firecrawl/firecrawl) for company research, and [MiroFish](https://github.com/666ghj/MiroFish) for simulating customer reactions to a recommendation.

Skipped because they're paid or closed: ElevenLabs, Canva AI, Higgsfield, Manus, Earshot (pricing unclear).
