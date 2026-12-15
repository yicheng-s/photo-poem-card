# Style presets

Each preset pairs a Chinese text face with an English script face, and fixes the optical width each line should occupy. Matching a face to the photo's temperament matters more than picking the "prettiest" one: a hand-inked face over a modern glass tower reads as a mistake.

| Preset | Chinese face | English face | Temperament | Typical photos |
|---|---|---|---|---|
| `classic` | 华文宋体 STSong | Edwardian Script ITC | printed book, restrained | backlit grass, reeds, sea, dusk fields, quiet seasons |
| `soft` | 华文楷体 STKaiti | Freestyle Script | warm, hand-set | flowers, tea, bread, hands, home interiors, pets |
| `handwrite` | 华文行楷 STXingkai | Segoe Script | diary, travel note | streets, trains, markets, casual phone snapshots |
| `modern` | 思源黑体 Noto Sans SC | Pristina | gallery label, minimal | city, architecture, concrete, glass, graphic frames |
| `classical` | 华文隶书 STLiti | Vladimir Script | inscription, heritage | temples, old towns, stone, lanterns, ink-wash scenes |
| `bold` | 华文中宋 STZhongsong | Script Bold | poster, high contrast | sunset drama, storms, big mountains, strong shadow |

## Font stacks (first available file wins)

`classic`
- zh: `STSONG.TTF`, `Songti.ttc`, `NotoSerifSC-VF.ttf`, `simsun.ttc`, `NotoSerifCJKsc-Regular.otf`
- en: `ITCEDSCR.TTF`, `EdwardianScriptITC.ttf`, `PALSCRI.TTF`, `Apple Chancery.ttf`, `SnellRoundhand.ttc`

`soft`
- zh: `STKAITI.TTF`, `Kaiti.ttc`, `simkai.ttf`, `STFANGSO.TTF`, `Songti.ttc`
- en: `FREESCPT.TTF`, `SegoeScript.ttf`, `Bradley Hand ITC.ttf`, `PRISTINA.TTF`, `ITCEDSCR.TTF`

`handwrite`
- zh: `STXINGKA.TTF`, `FZSTK.TTF`, `Xingkai.ttc`, `STCAIYUN.TTF`, `STKAITI.TTF`
- en: `segoesc.ttf`, `SegoeScript.ttf`, `BRUSHSCI.TTF`, `Bradley Hand ITC.ttf`, `Inkfree.ttf`

`modern`
- zh: `NotoSansSC-VF.ttf`, `msyh.ttc`, `PingFang.ttc`, `Deng.ttf`, `simhei.ttf`
- en: `PRISTINA.TTF`, `SnellRoundhand.ttc`, `ITCEDSCR.TTF`, `segoesc.ttf`

`classical`
- zh: `STLITI.TTF`, `SIMLI.TTF`, `STZHONGS.TTF`, `Baoli.ttc`, `STSONG.TTF`
- en: `VIVALDII.TTF`, `VLADIMIR.TTF`, `SnellRoundhand.ttc`, `PALSCRI.TTF`, `ITCEDSCR.TTF`

`bold`
- zh: `STZHONGS.TTF`, `STHUPO.TTF`, `NotoSerifSC-VF.ttf`, `msyhbd.ttc`, `simhei.ttf`
- en: `SCRIPTBL.TTF`, `BRUSHSCI.TTF`, `MISTRAL.TTF`, `segoescb.ttf`

Font directories searched: `%WINDIR%\Fonts`, `%LOCALAPPDATA%\Microsoft\Windows\Fonts`, `/System/Library/Fonts`, `/System/Library/Fonts/Supplemental`, `/Library/Fonts`, `~/Library/Fonts`, `/usr/share/fonts`, `/usr/local/share/fonts`, `~/.fonts`, `~/.local/share/fonts`. A bare filename passed to `--zh-font` / `--en-font` is resolved through the same directories.

## Cross-platform notes

- **macOS**: 宋体/楷体/隶书 ship as `Songti.ttc`, `Kaiti.ttc`, `Baoli.ttc`, `Xingkai.ttc`; script faces as `Apple Chancery.ttf`, `SnellRoundhand.ttc`. Presets already list them, so no override is usually needed.
- **Linux**: install `fonts-noto-cjk` for Chinese and `fonts-urw-base35` (or `fonts-script`) for script faces. Noto Serif SC and Noto Sans SC cover `classic`, `modern`; for the other presets, any Dingbat-free script face such as `URW Chancery L` works — pass it with `--en-font`.
- **Missing script face**: the card still works with a serif italic, but the "poem" feel drops. Prefer solving the font over substituting silently, and tell the user what was substituted.

## Mixing across a series

For a coherent set (one subject, several photos), keep the preset fixed and let only the captions vary. Switch presets only when the subject changes register — city to nature, heritage to daily life.