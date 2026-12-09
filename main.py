"""Milo Animation Formula: writes the scene-locked formula to /output/entry.txt.

Stdlib only. Deterministic: same bytes on every run.
"""

import os

ENTRY = (
    "MILO — SCENE-LOCKED FORMULA. Follow verbatim.\n"
    "\n"
    "CHARACTER LOCK — paste unchanged into every prompt: Milo, orange tabby, cream belly, "
    "white chest, green eyes, pink nose, torn left ear, red scarf. Same cat, never re-described.\n"
    "\n"
    "SOUND LOCK: rain -20 dB always; lantern hum 110 Hz sine + chime -26 dB; "
    "no music, no voice; mix -16 LUFS.\n"
    "\n"
    "PROMPT FORMULA: [CHARACTER LOCK] + [SCENE] + [CAMERA] + [LIGHT: warm glow vs cold blue rain] "
    "+ [SOUND LOCK] + 'no text, no extra animals, no drift'. Seed 7, 24fps, 5s.\n"
    "\n"
    "SCENES: 1 Street: Milo under an awning, wide. "
    "2 Alley: Milo follows a flickering lantern, tracking. "
    "3 Bridge: lantern lights, Milo reaches, close-up. "
    "4 Glow: Milo in warm light, slow push-in. "
    "5 Home: Milo carries lantern home, rain softens, crane up.\n"
    "\n"
    "WORKFLOW: 1) Lock one Milo reference, seed 7. "
    "2) Generate per formula; reject ear/scarf drift. "
    "3) Upscale 1080p; teal shadows, amber highlights. "
    "4) Lay rain+hum bed first; cut to it. "
    "5) QC back-to-back; drift = regenerate that scene only."
)


def main() -> None:
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "output"
        os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
