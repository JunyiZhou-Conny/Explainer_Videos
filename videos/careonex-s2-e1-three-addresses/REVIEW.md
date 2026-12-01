# REVIEW · CareOneX S2 E1 · One program, three addresses

**Review waiver:** Conny's review is optional by default since 2026-10-22. This episode was produced
overnight by agents (scene agents in four batches, then one assembly/QA agent) and has not been
reviewed by a person.

**Human review:** listening sign-off given by Conny on 2026-12-01 for the whole of season 2, before publication: 「I sign off on season 2, publish it」.

## Outputs (720p30, built 2026-12-01 with `e0tools/build24k.py -q m --jobs 2`, music seed 1)

| File (`output/`) | Duration | Audio |
| --- | --- | --- |
| `careonex-s2-e1-three-addresses_720p30.mp4` (clean, with music) | 1367.7 s = 22:48 | AAC 48 kHz |
| `careonex-s2-e1-three-addresses_720p30.zh-en.mp4` (bilingual subtitles burned in) | 1367.7 s = 22:48 | AAC 48 kHz |
| `careonex-s2-e1-three-addresses_part1_720p30.mp4` (S01–S06, one machine) | 698.4 s = 11:38 | AAC |
| `careonex-s2-e1-three-addresses_part2_720p30.mp4` (S07–S11, many machines) | 669.3 s = 11:09 | AAC |

Also written: `.nomusic.mp4` versions, `.srt` (en), `.zh.srt`, `.zh-en.srt/.ass` for the whole episode and
each part, `chapters*.txt`, `transcript.md`. Loudness: voice −15.3 LUFS, music −32.3 LUFS under speech,
−21.3 LUFS in gaps, peak −0.87 dBTP. The parts have soft subtitle files but no burned `zh-en.mp4` copy;
the burned bilingual copy exists only for the full episode.

## Length

Narration 3,465 words (≈ 22.4 min by `explainer.script`). The final runtime of 22:48 is about 16 % under
the brief's ~27 min target, so it stays inside the ±20 % band. Scene runtimes follow the Kokoro narration
of the current script. Nothing was cut for time. S08 (3:03 vs a planned ~4:18) and S10 (1:22 vs ~1:50)
are the scenes that run shortest against the brief.

| Scene | Starts | Length |
| --- | --- | --- |
| S01 Three addresses, one request | 00:00 | 1:27 |
| S02 A program is a process | 01:27 | 1:40 |
| S03 Ports are numbered doors | 03:07 | 1:27 |
| S04 Loopback vs every interface | 04:34 | 2:52 |
| S05 Anatomy of an HTTP request | 07:26 | 2:25 |
| S06 Status codes as a vocabulary | 09:51 | 1:47 |
| S07 Names: DNS | 11:38 | 2:28 |
| S08 Three ways to talk | 14:06 | 3:03 |
| S09 Who may knock | 17:09 | 2:49 |
| S10 A sealed envelope | 19:58 | 1:22 |
| S11 Recap and test yourself | 21:20 | 1:28 |

## What was checked

- All 11 scenes in `video.yaml` exist and render at 480p (scene agents) and 720p30 (final build, exit 0).
  Each scene was linted with `explainer.check`. The remaining findings are SMALL labels of 16–18 pt in the
  shared kit's boxes (e.g. "terminal", "LIBRARY", "porter"); they stay readable at 720p.
- ffprobe: H.264 1280×720 and an AAC audio stream on every final mp4. The full-episode durations match
  the sum of the scenes.
- Frames: the assembly agent looked at 4 frames per scene on the burned bilingual copy (start +3 s,
  one-third, two-thirds, end −2 s), 44 frames in all, plus extra frames at 7 s, 428 s, 852–856 s and
  1330–1358 s. The scene agents had already checked at least 3 frames per scene at 480p.
- Subtitles: Chinese renders above English on the burned copy throughout. Chinese glyphs come out
  correctly, and English terms are kept in the Chinese line (e.g. "mock mode", "load balancer").
  There are 336 zh cues and 404 en cues.
- Silence: `silencedetect` on the no-music track finds five gaps of 9–10 s (433, 669, 792, 1018,
  1186 s). These are the Pause-and-ponder timers (verified frame at 428 s); the music bed covers them
  in the music version. No other stretch longer than 6 s is silent.
- Privacy grep over the episode folder (scripts, yaml, scenes, subtitle files, transcript): no
  12-digit numbers, no e-mail addresses, no `awsapps`/SSO portal, no real `*.ecs.*.on.aws` host, no
  KB/data-source ids, no keys. The cloud address is always `<SERVICE_URL>`, and keys are `<API_KEY>`.
  The terminal prompt reads `you@mac:~$`, which is a generic prompt and not an address. The only
  "sso" hit is the brief's `aws sso login --profile …` exercise text, which is a profile name and not
  a portal URL.

## Fixes made during assembly

- S11: the `key?` chip at the Fargate door overlapped the "FARGATE TASK" label in the recap diagram.
  It was moved to the left of the door (`s11_recap.py:104`), re-previewed at 480p before the final
  build, and is clean in the final.

## Known limitations (cosmetic; left as is)

- S04: the "RETRIEVE CONTAINER · own network card" title touches the right edge of its box, and the
  pink "residents only 127.0.0.1" stickers sit close to the 8080/8765 door labels.
- S08: a "you interrupted" chip briefly overlaps the browser box. S10: the travelling envelope passes
  over the `web` label (in motion only).
- S11: the "443" door label touches the load-balancer box edge.
- The first ~2 s of S08 and a few scene openings are near-empty while the stage builds.
- INFERRED facts (Compose network name, `localhost:8080` refused inside `web`, `retrieve` not resolving
  on the Mac, TLS ending at the load balancer, PID 1) carry a PURPLE INFERRED tag on screen. They are
  settled by live captures L1/L1b/L1c/L7 in the brief, which have not been run.
- No burned bilingual copy for the two parts (the build only burns the full episode); use the full
  `zh-en.mp4` or load the part `.zh-en.srt/.ass` files.

## Decisions

- Kept the narration-driven length (22:48) instead of padding S08 to the brief's length. It is inside
  ±20 %, and adding narration overnight would have risked new sync and overlap defects.
- Used the 24 kHz music wrapper and the shared build lock, as the production guide asks. Music
  succeeded; no `--no-music` fallback was needed.
