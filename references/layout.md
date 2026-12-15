# Layout geometry

All numbers are fractions of the canvas; the canvas is always 3:4 (`height = width × 4 / 3`). They were measured from a reference card and reproduced by `scripts/compose.py`.

| Constant | Value | Meaning |
|---|---|---|
| `margin_x` | 0.0583 | white margin left and right of the photo |
| `photo_top` | 0.0620 | white margin above the photo |
| `photo_max_h` | 0.5000 | the photo never exceeds half the canvas height |
| `zh_pos` | 0.255 | Chinese block center, inside the zone below the photo |
| `en_pos` | 0.566 | English block center, in the same zone |
| `text_max_w` | 0.860 | hard width cap for any single line |
| `zh_gap` | 0.42 em | extra space between stacked Chinese lines |
| `en_gap` | 0.22 em | extra space between stacked English lines |
| `zh_target` | 0.38–0.43 W | optical width the Chinese line aims for, per preset |
| `en_target` | 0.53–0.58 W | optical width the English line aims for, per preset |

## How it is derived

- **Photo width** is `1 − 2 × margin_x = 0.883 W`, which puts the photo's left and right edges at exactly the same distance from the canvas edge. The photo is centered by equal margins, never by pixel rounding to one side.
- **Photo height** is whatever preserves the source aspect (`contain`), capped at `0.50 H`. Nothing is cropped, so the card never claims the photo was something it wasn't.
- **The zone** is everything below the photo: `zone = H − photo_bottom`. Captions are placed as fractions *of that zone*, not of the canvas, so a tall photo pushes the text down and a wide photo lets it breathe — the gap under the photo stays proportional instead of breaking.
- **Optical centering**: each line is rendered to a transparent layer, trimmed to its ink bounding box, then centered by that box. Italic swashes and CJK side-bearing therefore do not bias the line; `A` with a long tail still looks centered.
- **Size fitting**: the target width is converted into an em size by linear scaling and clamped to a per-language range (`0.038–0.070 W` Chinese, `0.050–0.130 W` English). A two-character line therefore cannot explode to poster size, and a long line shrinks instead of touching the margin.
- **Collision guard**: if stacked lines from both languages would overlap, the two blocks are pushed apart symmetrically.
- **Image quality**: upscaling uses Lanczos; when the factor is ≥ 1.02 an unsharp mask (`radius 1.6, 85%, threshold 3`) restores edge crispness without haloing. Downscaling never sharpens.

## Tuning a series

- Keep every number fixed across a set. Change only the preset if the subject changes register.
- If the type feels too small on mobile, raise `--width` (the proportion is unchanged) rather than nudging sizes: a 1800px canvas downsamples better in feeds.
- If a specific photo leaves an awkward bottom margin, the cause is an unusual aspect (very wide or very tall source). Prefer `--fit crop` for that one card over breaking the shared geometry.
- Avoid per-card `--paper` tints inside one series; the white ground is the signature.