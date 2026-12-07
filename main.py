#!/usr/bin/env python3
"""Best AI Video Formula for Animation - Lock Character, Sound & Quality.

Writes the LOCK-3 formula to /output/entry.txt (deterministic, stdlib only).
make.fun competition u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804
"""

import os

ENTRY = """LOCK-3: AI ANIMATION FORMULA
TOOLS: Midjourney, Kling, CapCut.
1 CHARACTER LOCK. Verbatim every prompt: 'Milo, small orange tabby, big green eyes, blue knitted scarf, Pixar-style 3D.' Seed 42 + milo.png, every scene; drift = re-roll.
2 TEMPLATE. [sheet]+[action]+[light]+[camera] - 9:16, 24fps, Pixar 3D, warm, motion 5/10, no text/limbs.
3 WORKFLOW. 3 beats, stills, 5s clips, edit. Reject scarf/eyes/style drift; re-roll, don't edit sheet.
4 SOUND LOCK. One voice/character: Milo = warm meow, ElevenLabs M1. Rain loop -18dB; one piano track 72 BPM, all scenes. Mix dialogue -12dB, music -24dB.
5 QUALITY LOCK. 1080x1920, 24fps, denoise .3, upscale x2; check paws/text every clip.
SCENES: S1 [sheet]+[walks in rain]+[dim]+[follow] - lantern unlit, rain+piano. S2 [sheet]+[lantern glows gold]+[gold]+[push] - rain turns to sparkles, music swells. S3 [sheet]+[shares light under umbrella]+[gold]+[wide] - friends: same lock each; meow M1, piano resolves.
CARRY-OVER: last frame starts each scene."""


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {path}: {len(ENTRY)} chars, {len(ENTRY.encode('utf-8'))} bytes")


if __name__ == "__main__":
    main()
