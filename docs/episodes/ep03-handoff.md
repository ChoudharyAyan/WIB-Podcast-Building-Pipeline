# Ep03 handoff: AI agents for management consultants

For Codex and Claude working on Episode 03 together. Read [AGENTS.md](../../AGENTS.md) first; the rules there still apply.

## The episode

| | |
|---|---|
| Id | `wib-003` (`uv run wib new wib-003 --number 03 --format solo`) |
| Title | AI agents for management consultants |
| Format | Solo, Ep01 setup: OBS screen capture plus Pixel face bubble bottom-left (WORKFLOW.md section 7) |
| Shoot | 2026-12-02 |
| Status | Pre-production. Ayan is sending more context (agents to show, script). Sections and cards in `episode.json` are placeholders until then. |
| Delivery folder | `~/Documents/Podcast WIB all files/Ep03/` (Output1, Output2, Instagram videos) |

## Who does what

| Claude | Codex |
|---|---|
| Script and section list with Ayan, camera and framing plan, board frames | Code changes to `wib/` the episode needs, with tests |
| Cut plan (`edit/cuts.json`), zooms, reel picks, card and cover copy | Motion graphics builds (Remotion, Hyperframes), render runs, `wib check` |
| Final look at every render before it goes to Ayan | Fixes for failures in WORKFLOW.md section 17 |

Either agent can run any stage if the other is out of usage. Claim it first.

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
