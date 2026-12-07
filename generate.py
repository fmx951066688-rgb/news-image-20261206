#!/usr/bin/env python3
"""make.fun bounty: Sum up 6 December's world news in one image.

https://make.fun/bounty/news-image-20261206

Draws output/entry.png (1024x1024 PNG, <= 1 MiB) with five stories from
6 December 2026. All embedded text is 33 words (limit: 50). No caption.

News used (foreign outlets, 5-6 Dec 2026, from the 2026-12-06 world-news
briefing; no Buffett item — that was a stale 4 Dec story):
  1. Republicans consider limits on Trump Iran war funding (CNN, 6 Dec)
  2. China coast guard expels Japanese fishing boat (Reuters, 6 Dec)
  3. Meloni and Le Pen meet in Rome (Reuters, 6 Dec)
  4. Trump appoints Waltz as White House press secretary (NY Post, 5 Dec)
  5. Fed leads a busy week of central-bank decisions (WSJ, 6 Dec)

Run:  python3 generate.py   (from this directory; writes output/entry.png)

Deterministic: no network, no random elements, no timestamps in the image.
Requires Python 3 + Pillow and the DejaVu fonts already on this machine.
"""

import os

from PIL import Image, ImageDraw, ImageFont

WIDTH, HEIGHT = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output", "entry.png")

TITLE = "WORLD NEWS"
DATE = "6 DECEMBER 2026"
HEADLINES = [
    "US weighs limits on Iran war funding",
    "China coast guard expels Japanese boat",
    "Meloni meets Le Pen in Rome",
    "Trump names Waltz press secretary",
    "Fed leads central-bank week",
]

# Accent colour per story (visual coding only, no extra text).
ACCENTS = [
    (255, 90, 90),
    (90, 180, 255),
    (255, 190, 70),
    (120, 220, 160),
    (200, 140, 255),
]

BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def load_font(size):
    """Load the bold DejaVu face at the requested size."""
    return ImageFont.truetype(BOLD, size)


def wrap_text(draw, text, font, max_width):
    """Split text into lines that fit max_width, word by word."""
    words, lines, current = text.split(), [], ""
    for word in words:
        trial = f"{current} {word}".strip()
        if draw.textlength(trial, font=font) <= max_width:
            current = trial
        else:
            lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def draw_background(img):
    """Paint a vertical navy gradient across the whole canvas."""
    top, bottom = (8, 22, 48), (16, 48, 92)
    px = img.load()
    for y in range(HEIGHT):
        t = y / (HEIGHT - 1)
        colour = tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3))
        for x in range(WIDTH):
            px[x, y] = colour


def draw_globe(draw):
    """Decorative globe (top-right): circle, meridians and equator, no text."""
    cx, cy, r = 880, 122, 88
    draw.ellipse([cx - r, cy - r, cx + r, cy + r],
                 outline=(90, 160, 230, 255), width=3)
    for k in range(-2, 3):
        draw.ellipse([cx - r + abs(k) * 22, cy - r, cx + r - abs(k) * 22, cy + r],
                     outline=(90, 160, 230, 110), width=2)
    draw.line([cx - r, cy, cx + r, cy], fill=(90, 160, 230, 110), width=2)
    draw.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=(255, 90, 90))


def draw_header(draw):
    """Red bar, title, date line and a white rule underneath."""
    draw.rectangle([64, 78, 76, 148], fill=(255, 90, 90))
    draw.text((96, 72), TITLE, font=load_font(72), fill=(255, 255, 255))
    draw.text((96, 158), DATE, font=load_font(30), fill=(160, 200, 240))
    draw.line([64, 210, 960, 210], fill=(255, 255, 255), width=2)


def draw_cards(draw):
    """Five numbered story cards, one per headline."""
    y = 246
    card_h, gap = 128, 18
    head_font = load_font(36)
    num_font = load_font(30)
    for i, (headline, accent) in enumerate(zip(HEADLINES, ACCENTS)):
        draw.rounded_rectangle([64, y, 960, y + card_h], radius=18,
                               fill=(255, 255, 255, 18),
                               outline=(255, 255, 255, 60), width=1)
        draw.rectangle([64, y, 72, y + card_h], fill=accent)
        draw.ellipse([104, y + 40, 156, y + 92], fill=accent)
        draw.text((130, y + 66), str(i + 1), font=num_font,
                  fill=(8, 22, 48), anchor="mm")
        lines = wrap_text(draw, headline, head_font, 720)
        line_y = y + 34 if len(lines) == 1 else y + 16
        for line in lines:
            draw.text((184, line_y), line, font=head_font, fill=(255, 255, 255))
            line_y += 46
        y += card_h + gap


def draw_footer(draw):
    """Bottom rule and five accent dots, no words.

    The dots reuse the five story accents in order, so the footer echoes
    the cards above it without adding any text of its own.
    """
    draw.line([64, 962, 960, 962], fill=(255, 255, 255), width=2)
    for i in range(5):
        draw.ellipse([440 + i * 32, 978, 456 + i * 32, 994], fill=ACCENTS[i])


def main():
    img = Image.new("RGB", (WIDTH, HEIGHT))
    draw_background(img)
    draw = ImageDraw.Draw(img, "RGBA")
    draw_globe(draw)
    draw_header(draw)
    draw_cards(draw)
    draw_footer(draw)

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    img.save(OUT, "PNG", optimize=True)

    # Verification (also printed for the submission record).
    all_text = [TITLE, DATE] + HEADLINES
    words = sum(len(t.split()) for t in all_text)
    size = os.path.getsize(OUT)
    print(f"wrote {OUT}")
    print(f"size: {img.size[0]}x{img.size[1]}  file: {size} bytes ({size / 1024:.1f} KiB)")
    print(f"embedded words: {words} (limit 50)")
    assert img.size == (1024, 1024)
    assert size <= 1024 * 1024, "file exceeds 1 MiB"
    assert words <= 50, "text exceeds 50 words"
    print("checks passed")


if __name__ == "__main__":
    main()
