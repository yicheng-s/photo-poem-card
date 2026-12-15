---
name: photo-poem-card
description: "Turn a single photograph into a 3:4 white-background poem card: the sharp original photo centered in the upper half, a poetic Chinese line and its English rendering in black art lettering below. Use whenever the user uploads a photo and asks for 诗意图卡 / 照片配诗 / 一句中文加英文翻译的卡片 / 白底留白语录图 / 摄影作品配文 / 3:4 竖版诗卡 / photo caption card / quote card / typographic photo poster, or wants a repeatable poetic card series from a set of photos."
---

# Photo Poem Card

## What this skill produces

One vertical card, ratio exactly **3:4**, pure white ground:

| Zone | Content | Placement |
|---|---|---|
| Upper | the user's photograph, unresampled content, sharpened | centered, 88.3% width, 6.2% top margin, ≤ 50% height |
| Middle | one poetic Chinese line | centered on its ink box, ~26% down the zone below the photo |
| Lower | the English rendering of that line | centered, in a script face, ~57% down the same zone |

Lettering is black (`#1B1B1B`), never colored, never boxed, never shadowed. The card should read like a printed art-book page: photograph, air, two lines of type, generous bottom margin.

**Composite in code, never by image generation.** The photo must stay the user's real pixels and the two lines must be perfect type. `scripts/compose.py` does both deterministically. Do not ask an image model to redraw either — it will redraw the photo and scramble the glyphs.

## Workflow

1. **Look at the photo before writing anything.** Read the image and name what is actually there: subject, season, hour, light direction, temperature, one small detail worth keeping (a reed catching sun, wet asphalt, a cat's ear).
2. **Write the pair.** Chinese first, then English as its poetic translation. Follow `references/caption-craft.md` — 6–14 Chinese characters, ≤ 7 English words, one concrete image instead of an abstract feeling. Use the user's own line verbatim if they supplied one; only translate it.
3. **Pick a style preset** whose face matches the photo's temperament (table below, details in `references/styles.md`).
4. **Render** with the script (see commands). Default canvas 1200×1600; keep it unless the user asks for another size.
5. **Check the output** against the Quality Gate, then deliver the PNG.

Ask the user only when the photo itself is missing or unreadable. Do not ask which style to use — choose, render, and offer alternatives afterwards if the mood is ambiguous.

## Caption craft, in short

- Chinese: a noun phrase that has been turned slightly (`一片毛茸茸的阳光`, `风把秋天吹得发亮`). Avoid slogans and stock phrases (`岁月静好`, `治愈系`, `温柔了时光`, `生活明朗`).
- English: same image, re-said in English — not a dictionary gloss. `一片毛茸茸的阳光` → `A stretch of fluffy sunlight`, not `A piece of hairy sunshine`.
- Keep both lines short enough to stay readable when the card is 240px wide.
- If the photo contains people, describe light, gesture or time — never identity, age or appearance.

## Style presets

| Preset | Chinese face | English face | Choose when |
|---|---|---|---|
| `classic` (default) | 华文宋体 / Songti | Edwardian Script | landscapes, backlight, reeds, sea, quiet seasons |
| `soft` | 华文楷体 / Kaiti | Freestyle Script | warm daily life, flowers, food, hands, home |
| `handwrite` | 华文行楷 / Xingkai | Segoe Script | travel, streets, casual snapshots, diary mood |
| `modern` | 思源黑体 / PingFang | Pristina | city, architecture, minimal geometry, graphic frames |
| `classical` | 华文隶书 / LiSu | Vladimir Script | heritage, temples, old towns, ink and stone |
| `bold` | 华文中宋 / Noto Serif | Script Bold | strong contrast, sunset drama, big nature |

Full font stacks and platform fallbacks: `references/styles.md`.

## Render

```bash
python scripts/compose.py \
  --image photo.jpg \
  --zh "一片毛茸茸的阳光" \
  --en "A stretch of fluffy sunlight" \
  --out card.png --style classic
```

Useful flags:

- `--zh "上半句|下半句"` — `|` forces a line break; same for `--en`
- `--width 1800` — larger canvas, same proportions (height = width × 4/3)
- `--fit crop` — fill the frame by center-cropping instead of keeping the whole photo
- `--zh-font PATH` / `--en-font PATH` — override a face (needed on machines without the Windows CJK set)
- `--zh-size 0.045` / `--en-size 0.10` — em size as a fraction of canvas width
- `--paper "#FAFAF8"` / `--ink "#111111"` — only when the user asks for a tinted ground
- `--spec cards.json` — batch, one entry per card: `{"image","zh","en","out","style"}`
- `--list-styles` — print the presets

Output is a PNG by default; `.jpg` output honors `--quality`.

## Quality Gate

Before delivering, confirm:

- Canvas is exactly 3:4 and the ground is pure white.
- The photograph is not cropped (unless `--fit crop` was used deliberately), is not blurry, and its left and right edges sit at equal distance from the canvas edges.
- Both lines are optically centered, solid black, fully inside the margins, and clear of the photo.
- The Chinese and English lines say the same thing, and both are free of typos.
- No shadow, gradient, border, sticker, emoji or watermark anywhere.
- At thumbnail size (240px wide) both lines are still legible.

If a typo or a collision appears, fix the argument and re-render; do not retouch the bitmap.

## Troubleshooting

- `Pillow is required` → `python -m pip install --upgrade pillow`
- `Cannot find a usable font` → pass `--zh-font` / `--en-font` with a real file path; see `references/styles.md` for macOS and Linux equivalents.
- CJK shows as boxes → the chosen face has no Chinese glyphs; override with a CJK face.
- Type feels too heavy or too light → adjust `--zh-size` / `--en-size` by ±0.005, or switch preset.
- The photo arrives small → the script upsamples with Lanczos and sharpens, but ask for the original file when the card is for print.
- A very wide or very tall photo leaves a thin strip → recommend `--fit crop` and confirm the crop with the user.

## Related references

- `references/styles.md` — preset anatomy, font stacks, cross-platform fallbacks.
- `references/caption-craft.md` — how to write the pair, with worked examples and anti-patterns.
- `references/layout.md` — exact geometry, why each number exists, how to tune a series.