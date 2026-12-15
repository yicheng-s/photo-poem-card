# photo-poem-card

把一张照片做成 **3:4 白底诗意图卡**：上半部分放高清原图，下半部分用黑色艺术字写一句中文诗，再配一句英文意译。

一个给 AI Agent 用的 Skill（技能包）：`SKILL.md` 教会 Agent 怎么读图、怎么写这两行字、怎么挑字体；`scripts/compose.py` 负责确定性地排版出图——原图不被重绘，文字不会糊。

![示例](examples/example-reed-light.jpg)

> 示例卡片由本仓库脚本渲染：`--zh "一片毛茸茸的阳光" --en "A stretch of fluffy sunlight" --style classic`

## 它解决什么问题

把"照片 + 两句诗"做成卡片，最容易踩两个坑：

1. 交给图像生成模型直接画，原图会被重绘、文字会变成乱码；
2. 自己用设计软件排，每张都要重新调字号、字距、留白。

所以这里的做法是：**文字由 Agent 写，版面由代码排**。照片只做 Lanczos 重采样和轻微锐化，一个字都不改。

## 版式

| 区域 | 内容 | 位置 |
|---|---|---|
| 上 | 用户原图（等比完整，不裁切） | 居中，占宽 88.3%，上留白 6.2% |
| 中 | 中文诗行 | 在照片下方区域内垂直 25.5% 处，按墨迹框光学居中 |
| 下 | 英文意译 | 同一区域 56.6% 处，手写体 |

画布默认 1200×1600（严格 3:4），底色纯白，文字 `#1B1B1B`。

## 安装

作为一个 Skill 使用，把整个目录放进你的技能目录即可，例如：

```bash
git clone https://github.com/<your-name>/photo-poem-card.git
cp -r photo-poem-card ~/workspace/.user_skills/
```

依赖只有一个：

```bash
python -m pip install --upgrade pillow
```

系统里需要有中文字体（宋体/楷体/隶书）和一个英文手写体（Edwardian Script、Segoe Script、Pristina 等）。Windows 自带即可；macOS、Linux 的字体对照与回退方案见 `references/styles.md`。

## 用法

```bash
python scripts/compose.py \
  --image photo.jpg \
  --zh "一片毛茸茸的阳光" \
  --en "A stretch of fluffy sunlight" \
  --out card.png --style classic
```

常用参数：

| 参数 | 作用 |
|---|---|
| `--zh "上半句\|下半句"` | `\|` 强制换行，`--en` 同理 |
| `--style classic\|soft\|handwrite\|modern\|classical\|bold` | 字体搭配预设，默认 `classic` |
| `--width 1800` | 放大画布，比例不变 |
| `--fit crop` | 居中裁切填满画框（默认 `contain`，保留整张原图） |
| `--zh-font/--en-font PATH` | 指定字体文件，跨平台替换时用 |
| `--zh-size 0.045` / `--en-size 0.10` | 以画布宽度为基准的字号比例 |
| `--spec cards.json` | 批量出图，每项含 `image/zh/en/out/style` |
| `--list-styles` | 列出预设 |

批量示例：

```json
[
  {"image": "a.jpg", "zh": "雨在替我说话", "en": "The rain speaks in my place", "out": "a.png", "style": "handwrite"},
  {"image": "b.jpg", "zh": "山在雾里慢慢醒来", "en": "The mountain wakes slowly in the mist", "out": "b.png", "style": "classic"}
]
```

## 六种字体气质

| 预设 | 中文 | 英文 | 适合 |
|---|---|---|---|
| `classic` | 华文宋体 | Edwardian Script | 逆光草穗、海、黄昏原野 |
| `soft` | 华文楷体 | Freestyle Script | 花、茶、手、家、宠物 |
| `handwrite` | 华文行楷 | Segoe Script | 街道、旅途、随手拍 |
| `modern` | 思源黑体 | Pristina | 城市、建筑、极简几何 |
| `classical` | 华文隶书 | Vladimir Script | 古镇、寺庙、碑石 |
| `bold` | 华文中宋 | Script Bold | 落日、风暴、强对比 |

## 目录结构

```
photo-poem-card/
├── SKILL.md                     # Agent 读的执行说明：流程、选题、质检
├── scripts/compose.py           # 确定性排版脚本
├── references/
│   ├── styles.md                # 预设与跨平台字体栈
│   ├── caption-craft.md         # 两行字怎么写（含 12 组范例与反例）
│   └── layout.md                # 版面数字的来源与调参方法
└── examples/example-reed-light.jpg
```

## English

A Skill that turns one photo into a 3:4 white poem card: the untouched, sharpened original in the upper half, a poetic Chinese line and its English rendering in black art lettering below. Text is written by the agent, layout is composed deterministically by `scripts/compose.py` — no image model touches the photo or the glyphs.

```bash
python scripts/compose.py --image photo.jpg --zh "一片毛茸茸的阳光" \
  --en "A stretch of fluffy sunlight" --out card.png --style classic
```

## License

MIT