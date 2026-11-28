"""Generate a synthetic test image (coloured shapes, NOT a face).

Run: python tests/make_test_image.py
Creates tests/fixtures/test-image.png — safe to commit and to use
in demos, because it depicts no person.
"""
from pathlib import Path

from PIL import Image, ImageDraw

OUT = Path(__file__).parent / "fixtures" / "test-image.png"


def main():
    OUT.parent.mkdir(parents=True, exist_ok=True)
    img = Image.new("RGB", (320, 240), color=(30, 60, 120))
    draw = ImageDraw.Draw(img)
    draw.ellipse([60, 40, 260, 200], fill=(220, 180, 60), outline=(255, 255, 255), width=3)
    draw.rectangle([100, 100, 220, 140], fill=(60, 180, 120))
    img.save(OUT, format="PNG")
    print(f"Wrote {OUT}")


if __name__ == "__main__":
    main()
