from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "assets" / "github-avatar-feibafly.png"
SIZE = 1024


def font(size: int, bold: bool = False) -> ImageFont.ImageFont:
    candidates = [
        "C:/Windows/Fonts/segoeuib.ttf" if bold else "C:/Windows/Fonts/segoeui.ttf",
        "C:/Windows/Fonts/arialbd.ttf" if bold else "C:/Windows/Fonts/arial.ttf",
    ]
    for candidate in candidates:
        path = Path(candidate)
        if path.exists():
            return ImageFont.truetype(str(path), size)
    return ImageFont.load_default()


def main() -> None:
    OUT.parent.mkdir(parents=True, exist_ok=True)
    img = Image.new("RGB", (SIZE, SIZE), "#08111f")
    draw = ImageDraw.Draw(img)

    for y in range(SIZE):
        t = y / (SIZE - 1)
        r = int(8 + 7 * t)
        g = int(17 + 26 * t)
        b = int(31 + 45 * t)
        draw.line((0, y, SIZE, y), fill=(r, g, b))

    teal = "#26d9c7"
    blue = "#4ea8ff"
    amber = "#ffb454"
    muted = "#1e3149"
    white = "#f8fbff"

    margin = 130
    draw.rounded_rectangle(
        (margin, margin, SIZE - margin, SIZE - margin),
        radius=155,
        outline=muted,
        width=14,
    )

    cx = SIZE // 2
    cy = SIZE // 2 + 18
    rail_w = 570
    rail_h = 280

    draw.line((cx - rail_w // 2, cy + 155, cx + rail_w // 2, cy + 155), fill=blue, width=18)
    draw.line((cx - rail_w // 2, cy - 155, cx - rail_w // 2, cy + 155), fill=blue, width=18)
    draw.line((cx + rail_w // 2, cy - 155, cx + rail_w // 2, cy + 155), fill=blue, width=18)
    draw.line((cx - rail_w // 2, cy - 155, cx + rail_w // 2, cy - 155), fill="#183452", width=10)

    draw.rounded_rectangle((cx - 145, cy - 118, cx + 145, cy + 118), radius=42, fill="#0f2235", outline=teal, width=12)
    draw.line((cx, cy - 118, cx, cy + 170), fill=teal, width=12)
    draw.ellipse((cx - 28, cy + 142, cx + 28, cy + 198), fill=amber)

    fnt = font(235, True)
    text = "F"
    box = draw.textbbox((0, 0), text, font=fnt)
    draw.text((cx - (box[2] - box[0]) / 2, cy - 156), text, font=fnt, fill=white)

    small = font(48, True)
    label = "AI + MOTION"
    label_box = draw.textbbox((0, 0), label, font=small)
    draw.text((cx - (label_box[2] - label_box[0]) / 2, SIZE - 178), label, font=small, fill="#9fb3c8")

    img.save(OUT)
    print(OUT)


if __name__ == "__main__":
    main()
