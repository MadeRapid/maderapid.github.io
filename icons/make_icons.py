"""Draws the Maderapid app icons. Run: python make_icons.py  (needs Pillow)

Hush:        a face in profile holding a finger to its lips: the "shh" gesture.
Who's There: a fist knocking on a door, with comic impact marks: the way an app knocks when it
             opens your mic or camera.

Each icon is white artwork on a rounded tile whose color shows the app state, so the same
drawing serves the exe icon, the tray icon and the website. Drawn at 1024 px, then downscaled.
"""
import math
import os
from PIL import Image, ImageChops, ImageDraw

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


def path(start, *segments):
    """Outline from start through (control, end) pairs; control None draws a straight edge."""
    pts, cur = [start], start
    for ctrl, end in segments:
        pts += [end] if ctrl is None else bezier(cur, ctrl, end)[1:]
        cur = end
    return pts


def clipped(img, art):
    """Composite art onto the tile, cut to the tile's rounded shape (art may run off its edges)."""
    art.putalpha(ImageChops.multiply(art.getchannel("A"), img.getchannel("A")))
    img.alpha_composite(art)
    return img


def triangle(d, x, y, a, r0, r1, half, fill=WHITE):
    """A comic impact mark: tip r0 from (x, y), base r1 away in direction a (degrees)."""
    ux, uy = math.cos(math.radians(a)), math.sin(math.radians(a))
    bx, by = x + r1 * ux, y + r1 * uy
    d.polygon([(x + r0 * ux, y + r0 * uy), (bx - half * uy, by + half * ux), (bx + half * uy, by - half * ux)], fill=fill)


def hush(state="idle"):
    color = HUSH_COLORS[state]
    img = tile(color)
    art = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(art)
    # face looking left: forehead, nose, lips, chin, neck, running off the right and bottom edges
    face = path((760, 0), ((700, 120), (690, 300)), ((680, 360), (560, 470)), (None, (630, 505)),
                ((640, 530), (600, 560)), ((625, 580), (600, 605)), ((650, 640), (620, 720)),
                ((650, 790), (740, 800)), ((760, 900), (760, S)), (None, (S, S)), (None, (S, 0)))
    d.polygon(face, fill=WHITE)
    # hand in front of the lips: index finger up, curled fist below, wrist off the bottom edge.
    # A tile-color gap around it sets it in front of the face.
    finger, fist, wrist, gap = (470, 330, 555, 760), (320, 660, 590, 900), (360, 850, 580, S), 26
    for box, rad in ((finger, 45), (fist, 110), (wrist, 0)):
        d.rounded_rectangle((box[0] - gap, box[1] - gap, box[2] + gap, box[3] + gap), radius=rad + gap, fill=color)
    for box, rad in ((finger, 45), (fist, 110), (wrist, 0)):
        d.rounded_rectangle(box, radius=rad, fill=WHITE)
    for y in (735, 805):  # creases between the curled fingers
        d.line(((320, y), (440, y)), fill=color, width=16)
    return clipped(img, art)


# Impact marks around the knock: (x, y, direction in degrees, tip distance, base distance, half base).
# Uneven on purpose, like a comic "knock knock". The live state knocks harder: more and bigger marks.
KNOCK = [(470, 400, 218, 40, 290, 52), (470, 420, 178, 50, 330, 46), (470, 440, 140, 60, 250, 36)]
KNOCK_LIVE = [(x, y, a, r0, r1 * 1.12, h * 1.25) for x, y, a, r0, r1, h in KNOCK] + [
    (520, 330, 255, 50, 230, 34), (500, 520, 108, 50, 220, 32)]


def whos_there(state="idle"):
    """The tile is the door: a knob at the bottom left, a fist knocking from the right."""
    color = WHOS_COLORS[state]
    img = tile(color)
    art = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(art)
    d.ellipse((150, 730, 330, 910), fill=WHITE)  # knob
    d.rounded_rectangle((222, 790, 258, 850), radius=18, fill=color)  # keyhole
    # forearm coming in from the bottom right, then the fist on top
    d.line(((700, 470), (840, 660)), fill=WHITE, width=200)  # wrist
    d.line(((840, 660), (1120, 1040)), fill=WHITE, width=270)  # sleeve
    fist = (500, 270, 800, 580)
    d.rounded_rectangle(fist, radius=120, fill=WHITE)
    for y in (350, 425, 500):  # finger creases facing the door
        d.line(((500, y), (610, y)), fill=color, width=18)
    d.line(((560, 560), (720, 560)), fill=color, width=18)  # thumb tucked under the fingers
    for t in KNOCK_LIVE if state == "live" else KNOCK:
        triangle(d, *t)
    return clipped(img, art)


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
