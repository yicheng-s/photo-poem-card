# Caption craft

The card lives or dies on two short lines. Rules first, examples after.

## Rules

**Chinese line**
- 6–14 characters. Shorter reads better; 8 is the sweet spot.
- Say what the eye sees, then tilt it slightly. A visible noun is the anchor; the abstraction rides on top of it. `一片毛茸茸的阳光` works because 阳光 is abstract but 毛茸茸 is physical.
- Prefer verbs that do something to a noun: `风把秋天吹得发亮`, `落日把海面烫了一下`.
- No slogans: `岁月静好`, `治愈系`, `生活明朗`, `温柔了时光`, `心之所向` — all banned.
- No 四字成语 chains, no exclamation marks, no emoji.
- Never assign a feeling to a person in the photo (`她笑得很甜`). Describe light, weather, gesture, duration.

**English line**
- ≤ 7 words, one clause. No sentence period.
- It is a poetic translation of the Chinese, not a gloss. Keep the same image, allow the metaphor to move: `一片毛茸茸的阳光` → `A stretch of fluffy sunlight`; a literal `A piece of hairy sunshine` fails.
- Capitalize the first word only. Script faces look best without title case.
- Avoid `the` pile-ups and abstract nouns (`the beauty of`, `a sense of`) — they flatten the line.
- Keep the same tense as the Chinese: a still image usually wants present or past simple.

**Pair discipline**
- Both lines must point at the same thing in the photo.
- If the Chinese is a noun phrase, let the English be a noun phrase too. Symmetry is what makes the two lines feel like one poem.
- Read them aloud once. If either line stumbles, rewrite it.

## Twelve worked pairs

| Photo | 中文 | English |
|---|---|---|
| reeds in backlight | 一片毛茸茸的阳光 | A stretch of fluffy sunlight |
| lake in late autumn | 风把秋天吹得发亮 | The wind polished the autumn |
| rain on a night street | 雨在替我说话 | The rain speaks in my place |
| vines on an old wall | 墙上长满了旧时光 | Old light grows on the wall |
| sea at sunset | 落日把海面烫了一下 | The sun left a burn on the sea |
| snow on bare branches | 雪落在没人走过的清晨 | Snow on a morning no one has walked |
| city skyline at night | 城市把夜空擦得很亮 | The city wipes the sky clean |
| cat asleep on a sill | 窗台上睡着一小团下午 | A small afternoon asleep on the sill |
| mountain in mist | 山在雾里慢慢醒来 | The mountain wakes slowly in the mist |
| sunflower field | 一整片田看着同一个方向 | A whole field facing one direction |
| old doorway | 门缝里漏出一线旧年 | A thread of last year through the door |
| ginkgo leaves on the ground | 地上铺了一层薄薄的秋 | A thin layer of autumn on the ground |

## Anti-patterns and repairs

- `美好的时光，值得被记录` → too general and it says nothing about this photo. Repair: name the light. `光落在草尖上,软了`.
- `Sunset is beautiful` → judgment, not image. Repair: `The sky is burning down slowly`.
- `一片美丽的芦苇荡,在阳光下闪闪发光` → too long, two clauses, adjective stacking. Repair: cut to one image, `芦苇把光揉碎了`.
- `A wonderful moment of peace and quiet` → abstract stacking. Repair: `Quiet, with the wind still moving`.
- `岁月静好,现世安稳` → stock phrase; refuse it and offer a concrete replacement instead.

## When the user supplies the line

- Use their Chinese exactly as written (fix only obvious typos, and tell them you did).
- Translate it poetically; do not "improve" their meaning.
- If their line is longer than 14 characters, keep it whole and let the script wrap it with `|` at a natural break rather than truncating it.

## Two-line captions

Long lines are allowed when the user wants them. Break with `|` at a breath point:

```
--zh "风把草穗吹成|一片毛茸茸的阳光"
--en "the wind turns reeds|into a stretch of fluffy sunlight"
```

Keep each fragment within the single-line limits, and keep the number of fragments equal in both languages when possible.