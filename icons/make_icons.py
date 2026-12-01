"""Draws the Maderapid app icons. Run: python make_icons.py  (needs Pillow)

Hush:        side-view lips against a finger, the "shh" gesture.
Who's There: a door with a comic knock burst, the way an app knocks when it opens your mic or camera.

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
    color = HUSH_COLORS[state]
    img = tile(color)
    d = ImageDraw.Draw(img)
    # lips in side view, puckered into a "<" against the finger: two rounded lobes meeting at a tip
    # two plump lips seen from the side, the upper one sticking out a little further.
    # Drawn on a layer cut off at the finger, so nothing shows on its other side.
    y = 548
    lips = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    for box, angle in (((290, y - 205, 760, y - 10), 9), ((330, y + 10, 760, y + 215), -9)):  # tilt into a "<"
        lip = Image.new("RGBA", (S, S), (0, 0, 0, 0))
        ImageDraw.Draw(lip).ellipse(box, fill=WHITE)
        lips.alpha_composite(lip.rotate(angle, center=(560, (box[1] + box[3]) / 2), resample=Image.BICUBIC))
    ld = ImageDraw.Draw(lips)
    ld.line(((250, y), (560, y)), fill=(0, 0, 0, 0), width=18)  # where the lips meet
    ld.rectangle((560, 0, S, S), fill=(0, 0, 0, 0))
    img.alpha_composite(lips)
    # index finger over the lips, running off the tile's bottom edge; a tile-color gap cuts it free.
    # No hand: a fist or knuckles below it read as other things at small sizes.
    fl, fr, top, gap = 560, 690, 230, 30
    d.rounded_rectangle((fl - gap, top - gap, fr + gap, S - 40), radius=65 + gap, fill=color)
    d.rounded_rectangle((fl, top, fr, S - 40), radius=65, fill=WHITE)
    return img


def whos_there(state="idle"):
    """A door being knocked; the live state knocks harder (five triangles instead of three)."""
    color = WHOS_COLORS[state]
    img = tile(color)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((220, 220, 560, 860), radius=170, corners=(True, True, False, False), fill=WHITE)
    d.ellipse((470, 525, 534, 589), fill=color)  # knob
    d.rectangle((180, 860, 600, 900), fill=WHITE)  # threshold
    # comic knock burst: triangles pointing back at the spot on the door that was knocked
    live = state == "live"
    cx, cy = 560, 470
    angles, r0, r1, half = ((-60, -30, 0, 30, 60), 110, 350, 44) if live else ((-45, 0, 45), 120, 320, 38)
    for a in angles:
        ux, uy = math.cos(math.radians(a)), math.sin(math.radians(a))
        bx, by = cx + r1 * ux, cy + r1 * uy
        d.polygon([(cx + r0 * ux, cy + r0 * uy), (bx - half * uy, by + half * ux), (bx + half * uy, by - half * ux)],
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
