#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Photo Poem Card — compose a 3:4 print-style card from one photograph.

Layout (proportional, measured from a reference card):
    +----------------------------+
    |      [ photo, sharp ]      |   top ~50%, centered, white margins
    |                            |
    |         中文诗行             |   centered on its ink box
    |   English poetic line      |   centered, script face
    +----------------------------+

The photograph is never redrawn: it is resampled with Lanczos and lightly
sharpened, so the card keeps the original pixels as truth.

Usage:
    python compose.py --image photo.jpg --zh "一片毛茸茸的阳光" \
        --en "A stretch of fluffy sunlight" --out card.png --style classic
    python compose.py --list-styles
    python compose.py --spec cards.json          # batch
"""

import argparse
import json
import os
import sys

try:
    from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps
except ImportError:  # pragma: no cover
    sys.exit("Pillow is required: python -m pip install --upgrade pillow")


# --------------------------------------------------------------------------- #
# Style presets: each pins a Chinese face, an English script face, and the
# optical width each line should roughly occupy on the canvas.
# --------------------------------------------------------------------------- #
PRESETS = {
    "classic": {
        "zh_fonts": ["STSONG.TTF", "Songti.ttc", "NotoSerifSC-VF.ttf", "simsun.ttc",
                     "NotoSerifCJKsc-Regular.otf"],
        "en_fonts": ["ITCEDSCR.TTF", "EdwardianScriptITC.ttf", "PALSCRI.TTF",
                     "Apple Chancery.ttf", "SnellRoundhand.ttc"],
        "zh_target": 0.400,
        "en_target": 0.560,
        "zh_tracking": 0.010,
    },
    "soft": {
        "zh_fonts": ["STKAITI.TTF", "Kaiti.ttc", "simkai.ttf", "STFANGSO.TTF", "Songti.ttc"],
        "en_fonts": ["FREESCPT.TTF", "SegoeScript.ttf", "Bradley Hand ITC.ttf", "PRISTINA.TTF",
                     "ITCEDSCR.TTF"],
        "zh_target": 0.420,
        "en_target": 0.545,
        "zh_tracking": 0.020,
    },
    "handwrite": {
        "zh_fonts": ["STXINGKA.TTF", "FZSTK.TTF", "Xingkai.ttc", "STCAIYUN.TTF", "STKAITI.TTF"],
        "en_fonts": ["segoesc.ttf", "SegoeScript.ttf", "BRUSHSCI.TTF", "Bradley Hand ITC.ttf",
                     "Inkfree.ttf"],
        "zh_target": 0.430,
        "en_target": 0.555,
        "zh_tracking": 0.015,
    },
    "modern": {
        "zh_fonts": ["NotoSansSC-VF.ttf", "msyh.ttc", "PingFang.ttc", "Deng.ttf", "simhei.ttf"],
        "en_fonts": ["PRISTINA.TTF", "SnellRoundhand.ttc", "ITCEDSCR.TTF", "segoesc.ttf"],
        "zh_target": 0.390,
        "en_target": 0.530,
        "zh_tracking": 0.060,
    },
    "classical": {
        "zh_fonts": ["STLITI.TTF", "SIMLI.TTF", "STZHONGS.TTF", "Baoli.ttc", "STSONG.TTF"],
        "en_fonts": ["VIVALDII.TTF", "VLADIMIR.TTF", "SnellRoundhand.ttc", "PALSCRI.TTF",
                     "ITCEDSCR.TTF"],
        "zh_target": 0.430,
        "en_target": 0.560,
        "zh_tracking": 0.040,
    },
    "bold": {
        "zh_fonts": ["STZHONGS.TTF", "STHUPO.TTF", "NotoSerifSC-VF.ttf", "msyhbd.ttc", "simhei.ttf"],
        "en_fonts": ["SCRIPTBL.TTF", "BRUSHSCI.TTF", "MISTRAL.TTF", "segoescb.ttf"],
        "zh_target": 0.420,
        "en_target": 0.575,
        "zh_tracking": 0.030,
    },
}

DEFAULT_STYLE = "classic"

FONT_DIRS = [
    os.path.join(os.environ.get("WINDIR", r"C:\Windows"), "Fonts"),
    os.path.expandvars(r"%LOCALAPPDATA%\Microsoft\Windows\Fonts"),
    "/System/Library/Fonts",
    "/System/Library/Fonts/Supplemental",
    "/Library/Fonts",
    os.path.expanduser("~/Library/Fonts"),
    "/usr/share/fonts",
    "/usr/local/share/fonts",
    os.path.expanduser("~/.fonts"),
    os.path.expanduser("~/.local/share/fonts"),
]

# Geometry, as fractions of the 3:4 canvas. These reproduce the reference card.
GEO = {
    "margin_x": 0.0583,     # side white margin
    "photo_top": 0.0620,    # white margin above the photograph
    "photo_max_h": 0.5000,  # photograph never takes more than half the height
    "zh_pos": 0.255,        # Chinese block center, inside the zone below the photo
    "en_pos": 0.566,        # English block center, same zone
    "zh_size": 0.0520,      # fallback Chinese size (em relative to canvas width)
    "text_max_w": 0.860,    # hard cap so no line can touch the margins
    "zh_gap": 0.42,         # extra space between stacked Chinese lines (em)
    "en_gap": 0.22,         # extra space between stacked English lines (em)
}


def find_font(candidates, override=None):
    """Resolve a font file: explicit path first, then preset candidates."""
    if override:
        if os.path.isfile(override):
            return override
        candidates = [override] + list(candidates)

    for name in candidates:
        for d in FONT_DIRS:
            if not d or not os.path.isdir(d):
                continue
            p = os.path.join(d, name)
            if os.path.isfile(p):
                return p

    wanted = [c.lower() for c in candidates]
    for d in FONT_DIRS:
        if not d or not os.path.isdir(d):
            continue
        try:
            entries = os.listdir(d)
        except OSError:
            continue
        for fn in entries:
            if any(w in fn.lower() for w in wanted):
                return os.path.join(d, fn)

    sys.exit(
        "Cannot find a usable font among: %s\n"
        "Pass one explicitly, e.g. --zh-font \"C:/Windows/Fonts/STSONG.TTF\"" % ", ".join(candidates)
    )


def load_font(path, size):
    for index in (0, 1, 2):
        try:
            return ImageFont.truetype(path, int(size), index=index)
        except OSError:
            continue
    raise OSError("Cannot load font: %s" % path)


def line_width(text, font, tracking=0.0):
    if not text:
        return 0
    track_px = tracking * font.size
    total = 0.0
    for i, ch in enumerate(text):
        total += font.getlength(ch)
        if i != len(text) - 1:
            total += track_px
    return total


def fit_size(text, font_path, target_px, lo_px, hi_px, tracking=0.0):
    """Pick an em size that lands the line near target_px wide (linear estimate)."""
    probe = load_font(font_path, hi_px)
    w = line_width(text, probe, tracking)
    if w <= 0:
        return hi_px
    return max(lo_px, min(hi_px, hi_px * (target_px / w)))


def draw_line(text, font_path, size, tracking, ink, max_w):
    """Render one line into a tight RGBA ink box, shrinking it if still too wide."""
    for _ in range(6):
        size = int(round(size))
        font = load_font(font_path, max(size, 6))
        w = line_width(text, font, tracking)
        if w <= max_w or size <= 6:
            break
        size = max(6, size * (max_w / w) * 0.995)

    font = load_font(font_path, max(int(round(size)), 6))
    track_px = tracking * font.size
    pad = int(font.size * 0.6)
    widths = [font.getlength(ch) for ch in text]
    total_w = sum(widths) + track_px * max(len(text) - 1, 0)
    ascent, descent = font.getmetrics()
    layer = Image.new("RGBA", (int(total_w) + pad * 2, ascent + descent + pad * 2), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    x = float(pad)
    for ch in text:
        d.text((x, pad), ch, font=font, fill=ink)
        x += font.getlength(ch) + track_px
    box = layer.getbbox()
    return layer.crop(box) if box else Image.new("RGBA", (1, 1), (0, 0, 0, 0))


def split_lines(value):
    if not value:
        return []
    return [ln.strip() for ln in str(value).replace("\r", "").split("|") if ln.strip()]


def build_block(lines, font_path, size, tracking, ink, max_w, gap_em):
    layers = [draw_line(ln, font_path, size, tracking, ink, max_w) for ln in lines]
    gap = int(round(size * gap_em))
    height = sum(l.size[1] for l in layers) + gap * (len(layers) - 1)
    return layers, height, gap


def prepare_photo(src, box_w, box_h, mode="contain"):
    """Resample the photograph into the box. Never crops unless mode='crop'."""
    im = ImageOps.exif_transpose(src).convert("RGB")
    scale = 1.0
    if mode == "crop":
        im = ImageOps.fit(im, (int(box_w), int(box_h)), Image.LANCZOS, centering=(0.5, 0.42))
    else:
        iw, ih = im.size
        if iw <= 0 or ih <= 0:
            sys.exit("The input image has no readable pixels.")
        scale = min(box_w / iw, box_h / ih)
        im = im.resize((max(1, round(iw * scale)), max(1, round(ih * scale))), Image.LANCZOS)

    if scale >= 1.02:
        im = im.filter(ImageFilter.UnsharpMask(radius=1.6, percent=85, threshold=3))
    return im


def hex_rgb(value, alpha=False):
    v = str(value).strip().lstrip("#")
    if len(v) == 3:
        v = "".join(c * 2 for c in v)
    r, g, b = int(v[0:2], 16), int(v[2:4], 16), int(v[4:6], 16)
    return (r, g, b, 255) if alpha else (r, g, b)


def compose(image_path, zh, en, out_path, style=DEFAULT_STYLE, width=1200,
            paper="#FFFFFF", ink="#1B1B1B", zh_font=None, en_font=None,
            zh_size=None, en_size=None, fit="contain", quality=95):
    if style not in PRESETS:
        sys.exit("Unknown style %r. Available: %s" % (style, ", ".join(sorted(PRESETS))))
    if fit not in ("contain", "crop"):
        sys.exit("--fit must be 'contain' or 'crop'")
    preset = PRESETS[style]

    zh_p = find_font(preset["zh_fonts"], zh_font)
    en_p = find_font(preset["en_fonts"], en_font)

    W = int(width)
    H = int(round(W * 4 / 3))
    ink_rgb = hex_rgb(ink, alpha=True)
    card = Image.new("RGB", (W, H), hex_rgb(paper))

    # --- photograph ------------------------------------------------------- #
    margin_x = GEO["margin_x"] * W
    photo = prepare_photo(Image.open(image_path), W - 2 * margin_x,
                          GEO["photo_max_h"] * H, fit)
    pw, ph = photo.size
    photo_y = round(GEO["photo_top"] * H)
    card.paste(photo, (round((W - pw) / 2), photo_y))

    # --- captions --------------------------------------------------------- #
    text_top = photo_y + ph
    zone = H - text_top
    max_w = GEO["text_max_w"] * W
    zh_lines, en_lines = split_lines(zh), split_lines(en)

    zh_block = en_block = None
    if zh_lines:
        zs = zh_size * W if zh_size else fit_size(
            max(zh_lines, key=len), zh_p, preset["zh_target"] * W,
            0.038 * W, 0.070 * W, preset["zh_tracking"])
        zh_block = build_block(zh_lines, zh_p, zs, preset["zh_tracking"], ink_rgb,
                               max_w, GEO["zh_gap"])
    if en_lines:
        es = en_size * W if en_size else fit_size(
            max(en_lines, key=len), en_p, preset["en_target"] * W, 0.050 * W, 0.130 * W, 0.0)
        en_block = build_block(en_lines, en_p, es, 0.0, ink_rgb, max_w, GEO["en_gap"])

    zh_center = text_top + GEO["zh_pos"] * zone
    en_center = text_top + GEO["en_pos"] * zone

    # keep the two blocks from colliding when lines stack up
    if zh_block and en_block:
        need = (zh_block[1] + en_block[1]) / 2 + 0.020 * H
        if en_center - zh_center < need:
            shift = (need - (en_center - zh_center)) / 2
            zh_center -= shift
            en_center += shift

    def paste_block(block, center_y):
        layers, height, gap = block
        y = center_y - height / 2
        for l in layers:
            card.paste(l, (round((W - l.size[0]) / 2), round(y)), l)
            y += l.size[1] + gap

    if zh_block:
        paste_block(zh_block, zh_center)
    if en_block:
        paste_block(en_block, en_center)

    out_dir = os.path.dirname(os.path.abspath(out_path))
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    if out_path.lower().endswith((".jpg", ".jpeg")):
        card.save(out_path, "JPEG", quality=quality, subsampling=0)
    else:
        card.save(out_path, "PNG")
    return out_path


def main():
    ap = argparse.ArgumentParser(description="Compose a 3:4 photo + poem card.")
    ap.add_argument("--image", help="source photograph")
    ap.add_argument("--zh", help="Chinese poetic line; use | to force a line break")
    ap.add_argument("--en", help="English poetic line; use | to force a line break")
    ap.add_argument("--out", help="output path (.png or .jpg)")
    ap.add_argument("--style", default=DEFAULT_STYLE, help="preset: " + ", ".join(sorted(PRESETS)))
    ap.add_argument("--width", type=int, default=1200, help="canvas width in px; height = width*4/3")
    ap.add_argument("--paper", default="#FFFFFF", help="background color")
    ap.add_argument("--ink", default="#1B1B1B", help="text color")
    ap.add_argument("--fit", default="contain", choices=["contain", "crop"],
                    help="contain keeps the whole photo; crop fills the frame")
    ap.add_argument("--zh-font", help="override the Chinese font file")
    ap.add_argument("--en-font", help="override the English font file")
    ap.add_argument("--zh-size", type=float, help="Chinese em size as a fraction of width, e.g. 0.05")
    ap.add_argument("--en-size", type=float, help="English em size as a fraction of width, e.g. 0.11")
    ap.add_argument("--quality", type=int, default=95, help="JPEG quality")
    ap.add_argument("--list-styles", action="store_true", help="print presets and exit")
    ap.add_argument("--spec", help="JSON file with a list of cards for batch rendering")
    args = ap.parse_args()

    if args.list_styles:
        for name in sorted(PRESETS):
            p = PRESETS[name]
            print("%-10s zh=%-18s en=%s" % (name, p["zh_fonts"][0], p["en_fonts"][0]))
        return

    if args.spec:
        with open(args.spec, "r", encoding="utf-8") as f:
            cards = json.load(f)
        if isinstance(cards, dict):
            cards = [cards]
        for i, c in enumerate(cards, 1):
            path = compose(
                c["image"], c.get("zh", ""), c.get("en", ""), c["out"],
                style=c.get("style", args.style),
                width=int(c.get("width", args.width)),
                paper=c.get("paper", args.paper),
                ink=c.get("ink", args.ink),
                fit=c.get("fit", args.fit),
                zh_font=c.get("zh_font", args.zh_font),
                en_font=c.get("en_font", args.en_font),
            )
            print("[%d/%d] %s" % (i, len(cards), path))
        return

    missing = [k for k in ("image", "out") if not getattr(args, k)]
    if missing:
        sys.exit("Missing required argument(s): " + ", ".join("--" + m for m in missing))

    print(compose(
        args.image, args.zh or "", args.en or "", args.out,
        style=args.style, width=args.width, paper=args.paper, ink=args.ink,
        zh_font=args.zh_font, en_font=args.en_font,
        zh_size=args.zh_size, en_size=args.en_size, fit=args.fit, quality=args.quality,
    ))


if __name__ == "__main__":
    main()