# WIB build runbook

For Claude (or Codex) building an episode. The readable guide, with the style rules and beat plans, is [README.md](README.md) beside this file. Follow both. The approved references are Ep03: the long video, teaser v3 and AI slop remover reel v2.

Do not brainstorm styles or offer variants. Build one version of each output in the approved style, check it, then show Ayan.

`PY` below means `.venv/bin/python` inside the pipeline repo (`~/Projects/wib-podcast-building-pipeline` on Ayan's Mac).

## 0. Start

1. Read `~/Projects/wib-podcast-building-pipeline/AGENTS.md` and its handoff log rule.
2. `zsh toolkit/start.sh 04 <episodes folder>` (from this folder) makes `Ep04/` with `Long form build/`, `Reels/teaser/`, `Reels/explainer/`, `shared/` (cutout tool, brand files, fonts) and `YouTube upload/`. It refuses to overwrite an existing build.
3. In the pipeline repo: `uv run wib new wib-004 --number 04 --format solo` (or `conversation`), fill in `episode.json`, and link the recordings into `episodes/wib-004/raw/` as `intro.mp4`, `a1.mp4` and so on. Raw files are read only.
4. `uv run wib ingest`, `wib review`, `wib transcribe` for the episode. Stop if a mic is silent or clipping and tell Ayan which take to re-record.
5. Keep at least 15 GB free. One build takes about 3 GB.

The toolkit still contains Ep03's content as a worked example (cuts, scenes, words). Replace it. Never let an Ep03 line, chapter, name fix, or screenshot survive into a new episode.

## 1. Long video (Output 2), in `Long form build/`

| Step | File or command | What to change per episode |
|---|---|---|
| Word timings that keep the "uh"s | `PY edit/wt.py` | take names |
| What the recording shows when | `PY edit/cls.py` | take names. Gives face, page and desktop ranges. Its brightness tests are tuned to Ep03's room, so check the result against frames |
| Tight cut | `PY edit/edl.py` | `END` (last second to keep per take), `DROP` (word ranges to remove: restarts, fumbles, repeats). Speed 1.1x, pauses cut to 0.19 s |
| Second listen | `PY edit/qa.py a1 a2`, then `PY edit/uh.py a1 a2`, then `edl.py` again | finds leftover fillers and writes them to `edit/extra.json` |
| Scene and time map | `film.py` | `HOLD` (moments showing the desktop or a stray app: hold a clean frame), `FACE` (when the camera is on), `CROP` in `kit.py` (the browser page inside the recording) |
| The story | `story.py` | everything. One `S("first words", view, elements)` line per scene, plus `UNITS` (chapters, slates, pills, accent colours) |
| Check the plan | `PY film.py` | fix every line flagged SHORT, LONG, SWITCH-INSIDE or VIEW/SRC |
| Look at frames | `zsh look.sh a1 0 /tmp/a1_0` | do this for every piece before rendering |
| Render | `PY render.py` with the Bash tool's `run_in_background` | finished pieces are skipped. About 4 minutes per 80 s piece |
| Music, mix | `PY music.py`, then `PY mix.py -3` | `FORM` and the unit list in `music.py` when the chapter count changes |
| Subtitles, chapters | `PY subs.py` | `names` (chapter titles), `FX` (spelling fixes) |
| Join | `PY finish.py` | nothing |
| Prove sync | `PY synccheck.py`, `PY piccheck.py` | sample times in `piccheck.py` |

Views: `F`, `F2` face full frame; `RF`, `LF` face card right or left; `PIP` small face with a screenshot; `PS`, `PSL` the screen at 1230 px with words beside it; `PB` big screen, words below; `K` graphics only; `Z` zoomed screen.
Elements: `W` words, `BEH` giant word behind the head, `LIST`, `CHIPS`, `STAT`, `IMG`, `DOCS`, `CMP` contrast cards, `FLOW`, `PIPE`, `LEVELS`, `STAMPS`, `ROWS`, `TILES`, `NAME`, `POSTER`, `OWN`. The last four hold Ep03 text inside `kit.py`, and the end card text is in `film.py`: rewrite both. Search the copied folder for `Episode 03` and `Episode 3` before rendering.

To redo one piece, move its `pieces/p_*.mp4` into `pieces/old/` and run `render.py` again. If its sounds changed, also run `music.py`, `mix.py -3` and `finish.py`.

## 2. Teaser, in `Reels/teaser/`

1. `cand.py`: transcribe candidate lines with fillers visible. `cut3.py`: set `F` (files), `X` (crop left edge per file, so the face is centred) and `P` (section, file, start, end). Speed 1.2x. Run `PY cut3.py video`, then move `voice_raw.wav` and `face.mp4` into `assets/`.
2. Transcribe `assets/voice_raw.wav` again and take all on-screen times from that, never from the raw recording.
3. `build.py`: the scenes. `DUR` and `VOICE` must match the cut. Set the same length in `make_music.py` and `mix.sh`.
4. Cutouts for words behind the head: export the frames as PNG, run `../../shared/seg <in> <out>`, encode as VP9 with alpha (`-c:v libvpx-vp9 -pix_fmt yuva420p -crf 22 -b:v 0 -g 15`).
5. `zsh mix.sh`. Target about -10.4 LUFS overall.
6. `zsh snap.sh sheet.png 0.5,2,4,... 6` and look at every scene, then `npx --yes hyperframes@0.10.9 check` and `npx --yes hyperframes@0.10.9 render -q delivery -o renders/raw.mp4`.

## 3. Explainer reel, in `Reels/explainer/`

1. `work/picks.json`: the lines, as section, take, start, end, longest pause, holes to cut. Then set the take list and crop in `cut.py` and run `PY cut.py video`. Speed 1x. `cut.py` reads `Long form build/edit/w_*.json`, so do step 1 of the long video first.
2. `PY wt.py` for word times. `build.py` for scenes. It borrows its base CSS from `../teaser/build.py`, so keep both folders.
3. Avatar, in `avatar/`: `anim.py` holds the hops, poses and lip sync (edit `T0`, `T1`, `HOPS` and the pose keys), then `node render.mjs frames.json f <width> <height>`, then encode `f/%04d.png` to `../assets/hero.webm` as VP9 with alpha, crf 16. `build.py` reads `path.json` for where he stands. Delete `f/` after the reel is approved, and ask Ayan first.
4. `zsh mix.sh`. Targets: voice about -9.0, music and effects about -23.4, overall about -9.4 LUFS.

## 4. Guest episode

Use `--format conversation`. The pipeline already syncs separate files by the clap, labels who is speaking from the two mics, and balances the voices. The Ep03-style build has only been used with one person, so make these changes the first time, then save them back into this toolkit:

1. Voice: run `shared/voices.py` from the pipeline repo after `ingest`. It writes one balanced file per take into `Long form build/voices/`, and `edit/edl.py` uses it instead of the camera sound. Take names must match. Keep the speaker label on each word in `w_*.json`.
2. Cutting: keep speed at 1.1x but set `KEEP` to about 0.35 s, so replies do not sound clipped. Never cut inside overlapping speech or a laugh. This is a starting value, so listen to two minutes before cutting the rest.
3. Camera: `FACE` ranges need a speaker (host, guest, both). Add one `F`, `RF`, `LF` and `PIP` crop per person, plus a two-shot, measured from `uv run wib frame`. Show whoever is talking. Open each chapter on the two-shot for about 3 s.
4. Both faces at once: `RF` for the guest and `LF` for Ayan, side by side, for the question and for disagreements.
5. A guest version of `NAME()` the first time they speak, with name and role exactly as the guest wrote them. The existing one is written for Ayan.
6. `BEH` only on a single-person shot. On the two-shot use `W` at the bottom.
7. `subs.py`: start a new cue when the speaker changes.
8. Prove it first: build one 60 to 90 s piece with both people, show Ayan, then do the rest.

If both voices are on one mono track, as in Ep02, there are no speaker labels. Mark who speaks by hand from the transcript and the picture, and tell Ayan the voices cannot be balanced separately.

## 5. Before showing Ayan

- Transcribe the finished file and read it against the cut. No fumble, repeat, clipped word, clap or "okay, cool".
- Every scene looked at as a frame. No text on a face, no cut chin or hair, no desktop, Dock or private data.
- Every on-screen word was said or shown. No invented number.
- Loudness measured on the final file, peak below -1 dBFS. Sync check passed.
- `SendUserFile` takes up to 20 MiB, so send a compressed copy and name the full-quality file. Teaser and reel: `-c:v libx264 -preset slow -b:v 2300k -maxrate 4200k -bufsize 7000k -c:a copy`.
- YouTube: thumbnail from `shared/thumb.html` (change "Episode 03" and the title, copy `brand/` and `fonts/` beside it, add a `cut.png` of the face), fields in the same layout as `Ep03/YouTube upload/Ep03-YouTube-fields.txt`.

## 6. Traps

- Run long renders with `run_in_background`. Under `nohup &` HyperFrames stops with "parent exited".
- Whisper hides "uh"s unless the prompt contains them. Keep the prompts in `wt.py` and `qa.py`.
- In the HTML, ids must be unique. A repeated id made the "LLM as a judge" text disappear.
- Cut on whole frames after the speed change, or picture and sound drift.
- Pin HyperFrames 0.10.9. Ask Ayan before installing or upgrading anything.
- Scripts and cutout tools belong in the episode folder, not a temp folder.
