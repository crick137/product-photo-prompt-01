#!/usr/bin/env python3
"""Write the product-photo prompt formula entry to /output/entry.txt."""

import os

ENTRY = (
    "FORMULA: Studio e-commerce photo of [PRODUCT: material, color, size], "
    "centered on [BACKGROUND: surface and color], lit by "
    "[LIGHTING: source, direction, softness], shot from [CAMERA ANGLE] "
    "with [LENS: focal length, aperture], [STYLE: mood]; sharp focus, "
    "true colors, soft shadow, no hands, text, or clutter.\n\n"
    "EXAMPLE: Studio e-commerce photo of a matte sage 90ml ceramic "
    "espresso cup, centered on a seamless warm-white backdrop, lit by "
    "soft diffused window light from the left, shot from a 45-degree "
    "front angle with an 85mm lens at f/8, minimalist premium style; "
    "sharp focus, true colors, soft shadow, no hands, text, or clutter.\n"
)


def main() -> None:
    # Guard both gates locally: under 120 words and within 1-780 chars.
    assert len(ENTRY.split()) < 120 and 1 <= len(ENTRY) <= 780
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
