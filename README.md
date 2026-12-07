[![make.fun · u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![rank](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/freehrdians-commits/ai-video-formula-animation/rank.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![reward](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/freehrdians-commits/ai-video-formula-animation/reward.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)

# Best AI Video Formula for Animation — Lock Character, Sound & Quality

Entry for the [make.fun bounty "Best AI Video Formula for Animation — Lock Character, Sound & Quality"](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804) ($2, 3 paid places).

A compact, repeatable formula for AI animation video: a prompt template,
a step-by-step workflow, a tool chain and exact settings that hold one
character, one sound and one look across every scene — applied scene by
scene to the example story "Milo the Orange Cat and the Rain Lantern".

## The formula

> AI VIDEO FORMULA — LOCK CHARACTER, SOUND & QUALITY. Toolchain: Midjourney v6 (sheet) → Kling 2.1 / Runway Gen-4 → ElevenLabs (voice) → CapCut → Topaz (upscale). Character lock: one sheet (front/side/back, 3 expressions), fixed seed 424242, same ref image + identical description in every prompt. Template: [STYLE] [CHARACTER] [ACTION] [SETTING] [LIGHT] [CAMERA] [MOTION] --seed 424242 --ar 9:16. Sound lock: one ElevenLabs voice per character (Milo: warm tenor, 65% stability); rain -18 dB, piano 60 BPM -24 dB, SFX -12 dB. Quality lock: 1080x1920, 24 fps, Pixar-style 3D, soft light, motion 5/10; upscale 2x, no re-grade. Milo — The Rain Lantern: S1 walks in rain, lantern unlit, wide shot; S2 lantern glows warm gold, rain turns to sparkles, close-up; S3 shares light with friends under one umbrella, crane up. Carry-over: last frame of each scene is the next scene's ref; re-check sheet + seed before every render.

995 characters. The three locks are the whole point: the character sheet +
fixed seed + reference image keep Milo the same cat in every scene, one
voice per character plus a fixed mix template keep the sound the same,
and one resolution, one style and one motion setting keep the look
unbroken — with the last frame of each scene carried into the next as
its reference image.

## Program

`main.py` (Python 3.13, standard library only, no network, no input
files) writes that formula to `$MAKEFUN_OUTPUT_DIR/entry.txt`, or to
`/output/entry.txt` when the variable is unset.

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
