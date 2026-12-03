# Ep03 handoff: AI agents for management consultants

For Codex and Claude working on Episode 03 together. Read [AGENTS.md](../../AGENTS.md) first; the rules there still apply.

## The episode

| | |
|---|---|
| Id | `wib-003` (`uv run wib new wib-003 --number 03 --format solo`) |
| Title | AI agents for management consultants |
| Format | Solo, two phone cameras plus OBS screen and mic (see format change below) |
| Shoot | 2026-12-02 |
| Status | Pre-production. Ayan is sending more context (agents to show, script). Sections and cards in `episode.json` are placeholders until then. |
| Delivery folder | `~/Documents/Podcast WIB all files/Ep03/` (Output1, Output2, Instagram videos) |

## Who does what

Claude owns all of Ep03 post-production: script and camera plan, cut plan, pipeline code changes, motion graphics and B-roll, renders, checks and delivery. Codex is the fallback. It picks up from the files only when Claude's usage runs out or something breaks, and does not start new work on Ep03 on its own.

## Ep03 format change (2026-12-02)

No more screen share with a face bubble. Two phone cameras (Pixel wide, OnePlus close) show Ayan talking. When he demos what he built, the picture cuts to the OBS screen recording with his voice over it. OBS records the screen and the mic only. Style references are Sandeep Swadia (chapter pill, explainer cards, text behind the speaker, animated B-roll) and Dwarkesh Patel (dark set, wide and close angles, minimal charts). The pipeline needs a solo two-camera layout (wide, close, screen) driven by the cut plan.

## How to hand off

1. Before starting, read the last 20 lines of `~/Projects/wib-hq/HANDOFF-LOG.md`. An open STARTED on `wib-003` by the other agent means wait or ask Ayan.
2. Log `STARTED`, do the work, log `DONE` with files and key numbers, or `PAUSED` with what's left.
3. Decisions that change the plan go in `episodes/wib-003/NOTES.md` (stays on the Mac) so the other agent sees them.
4. Code changes go on a branch and a PR to this repo. Never commit media or `episodes/wib-003/`.

## Carry over from Ep01 and Ep02

- Edit like Output1 of Ep01: continuous, no filler starts, false starts or OBS start and stop. Ayan does nothing in Resolve and doesn't review cut lists.
- Voice at about -10.4 LUFS with tighter compression, no reverb or denoise. Gentle zooms only (1.2x to 1.4x, 2 s ease). No burned-in captions on long form; ship an `.srt`.
- Visual copy follows the style guide: sentence case, WIB wordmark on every frame, no invented numbers.
- Speaking pace target 140 to 160 wpm (Ep01 ran fast).

## Open

- Agents to show, their order and mascots.
- Camera position and B-roll plan (brainstorming with Claude today).
- Tools chosen from [tools.md](../tools.md) for this episode.
