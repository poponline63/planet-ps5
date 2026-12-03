"""Render the chiaki-planet ASCII planet icon and logo.

A sphere drawn from characters, shaded by light direction, white glyphs on
black, with a small moon on larger sizes. Same ramp, light and continent
field as the ASCII Planet wallpaper.

Usage: python make_planet_icon.py <repo_root> [extra_out_dir]
Writes:
  gui/chiaking.ico                  multi-size app icon (16..256)
  gui/res/planet-icon.png           256 px window icon
  gui/res/planet-logo.png           512 px in-app logo (transparent bg)
"""
import math
import os
import sys

from PIL import Image, ImageDraw, ImageFont

RAMP = " .'`,:;-~=+*ox%#&@"
SUN = (0.55, -0.35, 0.76)
FONT_CANDIDATES = [
    r"C:\Windows\Fonts\CascadiaMono.ttf",
    r"C:\Windows\Fonts\consola.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",
]
ICO_SIZES = [16, 24, 32, 48, 64, 128, 256]
# Character columns across the planet diameter, per final icon size.
COLS_FOR_SIZE = {16: 9, 24: 11, 32: 13, 48: 17, 64: 21, 128: 30, 256: 42, 512: 58}


def font_path():
    for p in FONT_CANDIDATES:
        if os.path.exists(p):
            return p
    raise SystemExit("No monospace font found (Cascadia Mono / Consolas)")


def norm(v):
    m = math.sqrt(sum(c * c for c in v))
    return tuple(c / m for c in v)


def land(x, y, z):
    return (math.sin(2.9 * x + 0.4) + math.sin(3.7 * y + 1.1)
            + math.sin(4.3 * z - 0.6) + 0.45 * math.sin(7.1 * x + 5.2 * z))


def shade(lit):
    if lit <= 0:
        return " "
    return RAMP[min(len(RAMP) - 1, int(lit * len(RAMP)))]


def draw_sphere(draw, font, cx, cy, radius, cols, rot_y, rot_x, moon, alpha_floor):
    cell_w = 2 * radius / cols
    cell_h = cell_w * 1.6
    rows = int(math.ceil(2 * radius / cell_h))
    sun = norm(SUN)
    cya, sya = math.cos(rot_y), math.sin(rot_y)
    cxa, sxa = math.cos(rot_x), math.sin(rot_x)
    top = cy - rows * cell_h / 2
    for r in range(rows):
        py_pix = top + (r + 0.5) * cell_h
        py = (py_pix - cy) / radius
        for c in range(cols):
            px_pix = cx - radius + (c + 0.5) * cell_w
            px = (px_pix - cx) / radius
            rr = px * px + py * py
            if rr > 1:
                continue
            z = math.sqrt(1 - rr)
            y1 = py * cxa - z * sxa
            z1 = py * sxa + z * cxa
            x1 = px * cya + z1 * sya
            z2 = -px * sya + z1 * cya
            lit = max(0.0, x1 * sun[0] + y1 * sun[1] + z2 * sun[2])
            if not moon:
                if land(x1, y1, z2) > 0.15:
                    lit = min(1.0, lit * 1.15 + 0.12)
                else:
                    lit *= 0.42
            else:
                cr = math.sin(6 * x1 + 3 * y1) * math.sin(5 * z2)
                lit = min(1.0, lit * 0.85 + cr * 0.08)
            # Night side keeps a faint rim so the disc reads at small sizes.
            if lit < 0.06:
                lit = 0.06 if rr > 0.72 else 0.0
            ch = shade(lit)
            if ch == " ":
                continue
            a = int(255 * min(1.0, alpha_floor + lit * (1 - alpha_floor)))
            draw.text((px_pix, py_pix), ch, font=font, fill=(255, 255, 255, a), anchor="mm")


def render(size, transparent=False, with_moon=None):
    if with_moon is None:
        with_moon = size >= 48
    scale = 4
    S = size * scale
    bg = (0, 0, 0, 0) if transparent else (0, 0, 0, 255)
    img = Image.new("RGBA", (S, S), bg)
    d = ImageDraw.Draw(img)
    cols = COLS_FOR_SIZE.get(size, 42)
    radius = S * (0.38 if with_moon else 0.46)
    cx = S * (0.46 if with_moon else 0.5)
    cy = S * (0.54 if with_moon else 0.5)
    cell_w = 2 * radius / cols
    font = ImageFont.truetype(font_path(), max(6, int(cell_w * 1.55)))
    draw_sphere(d, font, cx, cy, radius, cols, 0.9, -0.22, False, 0.35 if size >= 48 else 0.55)
    if with_moon:
        mr = radius * 0.26
        mcols = max(5, int(cols * 0.32))
        mfont = ImageFont.truetype(font_path(), max(6, int(2 * mr / mcols * 1.55)))
        draw_sphere(d, mfont, S * 0.85, S * 0.15, mr, mcols, 0.4, 0.3, True, 0.4)
    return img.resize((size, size), Image.LANCZOS)


def main():
    root = sys.argv[1] if len(sys.argv) > 1 else os.getcwd()
    extra = sys.argv[2] if len(sys.argv) > 2 else None
    gui = os.path.join(root, "gui")
    frames = [render(s) for s in ICO_SIZES]
    ico = os.path.join(gui, "chiaking.ico")
    frames[-1].save(ico, format="ICO", sizes=[(s, s) for s in ICO_SIZES],
                    append_images=frames[:-1])
    icon_png = os.path.join(gui, "res", "planet-icon.png")
    frames[-1].save(icon_png)
    logo = render(512, transparent=True)
    logo_png = os.path.join(gui, "res", "planet-logo.png")
    logo.save(logo_png)
    outs = [ico, icon_png, logo_png]
    if extra:
        os.makedirs(extra, exist_ok=True)
        frames[-1].save(os.path.join(extra, "planet-icon-256.png"))
        logo.save(os.path.join(extra, "planet-logo-512.png"))
        sheet = Image.new("RGBA", (sum(ICO_SIZES) + 10 * len(ICO_SIZES) + 10, 276), (24, 24, 24, 255))
        x = 10
        for s, f in zip(ICO_SIZES, frames):
            sheet.paste(f, (x, 266 - s))
            x += s + 10
        sheet.save(os.path.join(extra, "planet-icon-sizes.png"))
    for p in outs:
        print(p, os.path.getsize(p))


if __name__ == "__main__":
    main()
