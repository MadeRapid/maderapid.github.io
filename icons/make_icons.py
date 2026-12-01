"""Draws the Maderapid app icons. Run: python make_icons.py  (needs Pillow)

Hush:        "<l", a chevron for pursed lips and a bar for the finger: the "shh" gesture.
Who's There: a door with comic knock bursts on both sides, the way an app knocks when it opens your mic or camera.

Each icon is white artwork on a rounded tile whose color shows the app state, so the same
drawing serves the exe icon, the tray icon and the website. Drawn at 1024 px, then downscaled.
"""
import math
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


def bezier(p0, p1, p2, n=40):
    return [((1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t * t * p2[0],
             (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t * t * p2[1]) for t in (i / n for i in range(n + 1))]


def hush(state="idle"):
    """Shh as two glyphs, "<l": a chevron for pursed lips and a bar for the finger in front of them."""
    color = HUSH_COLORS[state]
    img = tile(color)
    d = ImageDraw.Draw(img)
    w = 110
    d.line([(560, 330), (290, 530), (560, 730)], fill=WHITE, width=w, joint="curve")
    for x, y in ((560, 330), (290, 530), (560, 730)):  # round caps and tip
        d.ellipse((x - w / 2, y - w / 2, x + w / 2, y + w / 2), fill=WHITE)
    d.rounded_rectangle((650, 230, 760, 830), radius=55, fill=WHITE)
    return img


# Knock bursts: (x, y, direction in degrees, inner radius, outer radius, half width of the base).
# Placed by hand on both sides of the door and deliberately uneven, like a comic "knock knock".
KNOCK = [
    (682, 430, -55, 70, 230, 30), (682, 485, -8, 70, 265, 38), (682, 525, 38, 60, 185, 26),
    (342, 455, 200, 70, 245, 34), (342, 505, 152, 60, 180, 24),
]
KNOCK_LIVE = KNOCK + [
    (342, 395, 238, 60, 205, 28), (682, 580, 68, 60, 170, 24), (342, 575, 128, 60, 165, 22),
]


def whos_there(state="idle"):
    """A door being knocked on; the live state knocks harder (more, bigger bursts)."""
    color = WHOS_COLORS[state]
    img = tile(color)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((342, 220, 682, 860), radius=170, corners=(True, True, False, False), fill=WHITE)
    d.ellipse((598, 525, 662, 589), fill=color)  # knob
    d.rectangle((302, 860, 722, 900), fill=WHITE)  # threshold
    live = state == "live"
    for x, y, a, r0, r1, half in KNOCK_LIVE if live else KNOCK:
        if live:
            r1, half = min(r1 * 1.1, 285), half * 1.2
        ux, uy = math.cos(math.radians(a)), math.sin(math.radians(a))
        bx, by = x + r1 * ux, y + r1 * uy
        d.polygon([(x + r0 * ux, y + r0 * uy), (bx - half * uy, by + half * ux), (bx + half * uy, by - half * ux)],
                  fill=WHITE)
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
