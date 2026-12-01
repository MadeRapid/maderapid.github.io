"""Draws the Maderapid app icons. Run: python make_icons.py  (needs Pillow)

Hush:        a music note beside volume bars stepping down: music getting quieter.
Who's There: an eye looking through a keyhole, a door peephole for your PC.

Each icon is white artwork on a rounded tile whose color shows the app state, so the same
drawing serves the exe icon, the tray icon and the website. Drawn at 1024 px, then downscaled.
"""
import os
from PIL import Image, ImageDraw

S = 1024
OUT = os.path.dirname(os.path.abspath(__file__))
WHITE = (255, 255, 255, 255)

HUSH_COLORS = {"idle": "#4caf6a", "lowered": "#d9a330", "paused": "#4c8dff", "off": "#6e6e6e"}
WHOS_COLORS = {"idle": "#4c8dff", "live": "#e5534b"}


def tile(color):
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    ImageDraw.Draw(img).rounded_rectangle((40, 40, S - 40, S - 40), radius=230, fill=color)
    return img


def thick_line(d, a, b, w):
    d.line((a, b), fill=WHITE, width=w)
    for x, y in (a, b):  # round caps
        d.ellipse((x - w / 2, y - w / 2, x + w / 2, y + w / 2), fill=WHITE)


def bezier(p0, p1, p2, n=40):
    return [((1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t * t * p2[0],
             (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t * t * p2[1]) for t in (i / n for i in range(n + 1))]


def hush(state="idle"):
    img = tile(HUSH_COLORS[state])
    # note head: a tilted ellipse drawn on its own layer
    head = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    ImageDraw.Draw(head).ellipse((210, 610, 470, 790), fill=WHITE)
    head = head.rotate(22, center=(340, 700), resample=Image.BICUBIC)
    img.alpha_composite(head)
    d = ImageDraw.Draw(img)
    stem_x = 412
    d.rectangle((stem_x, 250, stem_x + 58, 690), fill=WHITE)
    # flag: area between two curves leaving the stem top
    outer = bezier((stem_x + 58, 250), (560, 330), (575, 520))
    inner = bezier((stem_x + 58, 360), (540, 420), (545, 545))
    d.polygon(outer + inner[::-1], fill=WHITE)
    # volume bars stepping down to the right
    base = 790
    for x, h in ((615, 330), (720, 220), (825, 110)):
        d.rounded_rectangle((x, base - h, x + 64, base), radius=32, fill=WHITE)
    return img


def whos_there(state="idle"):
    img = tile(WHOS_COLORS[state])
    d = ImageDraw.Draw(img)
    cx, cy, r = 512, 410, 215
    d.polygon([(cx - 105, cy + 120), (cx + 105, cy + 120), (cx + 175, 845), (cx - 175, 845)], fill=WHITE)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=WHITE)
    # the eye looking through: dark iris, pupil, catch light
    d.ellipse((cx - 125, cy - 125, cx + 125, cy + 125), fill="#16213a")
    d.ellipse((cx - 55, cy - 55, cx + 55, cy + 55), fill="#000000")
    d.ellipse((cx + 30, cy - 85, cx + 82, cy - 33), fill=WHITE)
    return img


def save(img, name):
    img.resize((512, 512), Image.LANCZOS).save(os.path.join(OUT, f"{name}.png"))
    img.save(os.path.join(OUT, f"{name}.ico"), sizes=[(n, n) for n in (16, 20, 24, 32, 40, 48, 64, 128, 256)])


def preview():
    """One sheet with every state at 256/64/32/16 px on light and dark, to judge small sizes."""
    rows = [hush(s) for s in HUSH_COLORS] + [whos_there(s) for s in WHOS_COLORS]
    sizes, pad = (256, 64, 32, 16), 24
    width = pad + sum(n + pad for n in sizes)
    sheet = Image.new("RGBA", (width * 2, len(rows) * (256 + pad) + pad), "#f4f4f4")
    ImageDraw.Draw(sheet).rectangle((width, 0, width * 2, sheet.height), fill="#1e1e1e")
    for i, img in enumerate(rows):
        for half in (0, width):
            x = half + pad
            for n in sizes:
                sheet.alpha_composite(img.resize((n, n), Image.LANCZOS), (x, pad + i * (256 + pad) + (256 - n) // 2))
                x += n + pad
    sheet.save(os.path.join(OUT, "preview.png"))


if __name__ == "__main__":
    assert hush().getpixel((S // 2, 30))[3] == 0 and hush().getpixel((S // 2, 100))[3] == 255  # tile has margin
    save(hush(), "hush")
    save(whos_there(), "whos-there")
    preview()
    print("wrote", sorted(f for f in os.listdir(OUT) if not f.endswith(".py")))
