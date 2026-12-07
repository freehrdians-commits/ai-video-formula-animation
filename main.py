#!/usr/bin/env python3
"""Best AI Video Formula for Animation -- Lock Character, Sound & Quality.

Writes the formula (<=1000 chars, UTF-8) to /output/entry.txt.
Stdlib only. Deterministic: the same text on every run.
"""

import os

ENTRY = """AI VIDEO FORMULA -- LOCK CHARACTER, SOUND & QUALITY

TOOLCHAIN: Midjourney v6 (sheet) -> Kling 2.1 / Runway Gen-4 -> ElevenLabs (voice) -> CapCut -> Topaz (upscale).

CHARACTER LOCK: one sheet: front/side/back, 3 expressions. Fixed seed 424242. Same ref image + identical description in every prompt; never retype traits.

TEMPLATE: [STYLE] [CHARACTER] [ACTION] [SETTING] [LIGHT] [CAMERA] [MOTION] --seed 424242 --ar 9:16.

SOUND LOCK: one ElevenLabs voice per character (Milo: warm tenor, 65% stability). Rain -18 dB, piano 60 BPM -24 dB, SFX -12 dB; same mix every scene.

QUALITY LOCK: 1080x1920, 24 fps, Pixar-style 3D, soft light, motion 5/10; upscale 2x, no re-grade.

MILO -- THE RAIN LANTERN (seed 424242): S1 Milo walks in rain, lantern unlit, wide shot. S2 lantern glows warm gold, rain turns to sparkles, close-up. S3 Milo shares light with friends under one umbrella, crane up.

CARRY-OVER: last frame of each scene is the next scene's ref; re-check sheet + seed before every render."""

MAX_CHARS = 1000


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= MAX_CHARS, f"entry is {len(text)} chars"
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {path}: {len(text)} chars")


if __name__ == "__main__":
    main()
