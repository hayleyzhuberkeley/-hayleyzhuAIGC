---
name: symphony-shoppable-video
description: >
  Generates Symphony Creative Studio short-video shot lists: per-shot AI-video
  generation prompts, a 4-beat 15s vertical (9:16) structure, and overlay/CTA copy for
  ads with AI-generated (no real-face) characters. Use whenever the user wants to
  CREATE such a video or its prompts — a 带货/shoppable or brand short video, a video
  mimicking a show or campaign's visual language (e.g. Screen Time) to sell a product,
  a batch around one hero product, a UGC ad script, or turning a concept into Symphony
  prompts. Runs a short English intake Q&A first to lock language, video type, hook,
  and text treatment; on-screen text and VO are localized (Chinese + English default).
  Trigger phrases: "Symphony", "Symphony Creative Studio", "shoppable short",
  "带货短视频", "竖屏广告", "微短剧带货", "品牌短视频", "UGC ad script",
  "AI 生成短视频广告", "做一条/一批短视频卖货". Do NOT use for: long-form or non-15s
  video; live-action shoots with real talent; static images/posters; caption-only or
  translation-only tasks; written copy with no video.
---

# Symphony 带货短视频 Prompt 生成器

把任意「IP/视觉风格 × 产品 × 促销」翻成 Symphony 可执行的 15s 竖屏分镜。
硬约束：成片永远 = 15 秒 · 9:16 · 全 AI 无真人脸。

## STEP 0 — 入场问答（先问，全部用英文问，问完再开始写）

先读 symphony-prefs（见 STEP 7），用已知偏好预填默认值，只问未记录或本次可能不同的项。

1. LANGUAGE — "Which language(s) for on-screen text & voiceover? (Default: Chinese + English. Any other on request, e.g. Spanish.)"
2. VIDEO TYPE — "Brand video or shoppable (带货) video?"
   - Brand = mood / awareness, hero the product & vibe, soft CTA.
   - Shoppable = direct response: price + urgency + product card + Shop Now.
3. HOOK TYPE — "Which opening hook do you want?"
   a) Sensory jolt — sudden power-cut / lights kill
   b) The screen speaks — UNKNOWN text / blue card demands a secret
   c) Countdown — time pressure / "TIME'S UP"
   d) POV deadpan text-hook
   e) UGC creator — "I found them"
   f) It's watching you / doppelgänger
4. REGISTER — "Cinematic hero film, or organic UGC creator style?"
5. PRODUCT — "Hero product + brand + real price / promo? (or TBC)"
6. VISUAL ANCHOR / IP — "Which show or campaign's visual language should it mimic? What's the ownable anchor? (e.g. Screen Time electric-blue card)"
7. SCOPE — "Single video or a batch? If batch: how many, and which commercial levers? (price reversal / countdown / discount / link / social proof / new arrival)"
8. TEXT TREATMENT — "Do you want on-screen text?"
   - Small subtitles / captions: model-generated ones look rough (blurry, jittery, misspelled) -> render as a POST OVERLAY.
   - Large display / command text (e.g. REVEAL A SECRET, few words, bold, centered): renders well and IS the visual anchor -> can be model-generated or a designed overlay.
   - Default: no caption subtitles; keep only the large command text + product card.

## STEP 1 — 锁「共用规格」（先锁，后面所有镜头复用）

下面两个 **【锁】** 块是「逐字复制 (paste verbatim)」块：写满一次，之后每一镜的画面 prompt 里
原封不动粘进去，一个字都不改。它们是「人物不漂移 + 风格一致」的保险。

- 🔒【CHAR 锁 · 逐字复制】[肤色] + [发型] + [年龄/体态/气质]，AI-generated, synthetic, not a real person
- 🔒【LOOK 锁 · 逐字复制】把 STEP 0 的视觉锚点/IP 翻成**可渲染的具体名词串**，固定一次、每镜复用：
  [镜头/焦段，如 35mm anamorphic] + [胶片/调色，如 Kodak Portra grade, teal-orange] +
  [配色，如 electric-blue + cold steel] + [布光，如 hard cold key from screen, deep shadows] +
  [质感，如 fine film grain, subtle CRT scanlines]
  —— 禁用空泛词（cinematic / aesthetic / beautiful / high-quality / glossy）。见 STEP 3 的对照表。
- 【产品（视觉描述，不写品牌名）】[款式/版型] + [洗水/颜色] + [关键细节]
  ← ⚠️ 画面 prompt 里**只描述看得见的样子**，绝不写品牌名（品牌名让模型去渲 logo → 糊）。
- 【真实价格】[原价] -> [现价]（[折扣]）  ← 必须真实，做不出标 TBC（只走 overlay）
- 【视觉锚点（叙事/道具层）】[一眼认出的可拥有元素，如：电光蓝卡 + 底部波形]（注意：上面的字也走 overlay）
- 【音频系统】铺垫：[低频/张力声] -> 反转：[硬切静音 -> 明亮UI音]；存在用[处理后的声线]
- 【语言】on-screen 文字 + VO 的目标语言（来自 STEP 0）：[默认 中文/英文]
- 【约束】9:16 · 15s · 全AI无真人脸 · 品牌安全（恐怖风格化不血腥，反转≤11s）

## STEP 2 — 4 拍分镜（15s 配比 2/6/3/4s，每拍写满 4 列）

| 拍 | 时间 | 画面 prompt（只写看得见的单一动作·英文） | 屏幕文字（overlay·本地化） | 音频 / VO（本地化） | 转场 |
|----|----|----|----|----|----|
| HOOK | 0–2s | [人物串] + [单品] + [日常动作] + [环境] + [布光] + [运镜] + 9:16 | — | [2秒感官钩子声] | — |
| BUILD | 2–9s | [锚点画面] / 切 [人物反应单一动作]（拆多镜来回切） | [指令字递进 A->B->C] | [张力声 + 处理声线] | [glitch] |
| 第3拍 | 9–11s | **按 register 二选一（下方说明）** | — | [关键台词] -> [硬切/留白] | — |
| CTA | 11–15s | [锚点变身购物UI，单品英雄镜头] | [SECRET REVEALED✓ -> 商品卡：品牌·价格·CTA] | [落点台词] + 明亮pop | — |

**第 3 拍 = 可换槽，跟着 register 选，别硬套恐怖：**
- **A · 恐怖反转 (REVERSAL)** — 配 Screen Time / 惊悚锚点：`人物表情 terror -> confusion -> relief`；台词揭悬念 -> record-scratch / 硬切静音。
- **B · 软落点 (TURN / PAYOFF)** — 配氛围片、UGC、生活方式（如香水、家居、美妆）：`人物一个安静收束动作或半笑不答`；台词轻收 -> 自然留白。
- 判据：HOOK 用了恐怖/悬念钩子 -> 走 A；用了感官/生活/UGC 钩子 -> 走 B。锚点和 🔒LOOK 锁两种都照常复用，只是情绪曲线不同。

注：VIDEO TYPE = Brand 时，CTA 拍弱化价格/商品卡，强调氛围与品牌名；= 带货时按上表全开。

## STEP 3 — 单镜 prompt 模板（按槽填，空槽就删，别留占位）

固定槽位顺序，逐镜照填。两个 🔒 锁块逐字粘进来：

```
[🔒CHAR 锁] + [产品·视觉描述无品牌] + [ONE 单一动作] + [环境]
+ [🔒LOOK 锁] + [一个运镜] + 9:16
```

⛔ 画面 prompt 里**绝不出现**（出现就糊/拼错 —— 这是 #1 痛点）：
品牌名 / 价格 / 数字 / 任何要被读出来的字 / logo / 商品卡 / UI 文案 / 字幕。
→ 全部 100% 走后期 overlay（见 STEP 5）。
唯一例外：作为视觉锚点的大字指令（几词·粗·居中），且你**明确**要模型生成它时——
其余一律不写进画面。

### 「vibe 不对」修法：空泛词 → 具体可渲染名词（必须替换）

模型把空泛词渲成「平均脸」，所以片子读着对、看着平。建表替换，写进 🔒LOOK 锁一次定死：

| ❌ 空泛（删） | ✅ 具体（写这个） |
|----|----|
| cinematic | 35mm anamorphic, shallow depth of field, lens flare |
| beautiful lighting | hard cold key from the TV screen, deep falloff shadows |
| glossy / high-quality grade | Kodak Portra-style grade, lifted blacks, teal-orange |
| moody | low-key, single practical light, 80% frame in shadow |
| aesthetic vibe | 1990s VHS texture, fine grain, slight chromatic aberration |
| nice apartment | cramped studio, warm tungsten lamp, clothes on the floor |

判据：每个形容词都能让你脑里浮出**一个具体画面**才合格；浮不出来 = 还太空泛，继续替。

### bad → good（照着学，不是背规则）

**痛点①（字渲糊）**
- ❌ `woman in a Gap denim corset, "50% OFF" on screen, brand logo bottom right, 9:16`
  （品牌名 + 价格 + logo 全写进画面 → 模型渲出乱码字 + 假 logo）
- ✅ `[🔒CHAR] in a structured medium-wash denim corset top, sweetheart neckline,
  peplum hem, adjusting the bodice once, dark studio apartment, [🔒LOOK],
  slow push-in, 9:16`
  （价格/品牌/折扣 → 全部 overlay，画面只剩看得见的衣服）

**痛点②（读着对看着平）**
- ❌ `woman on a couch at night, cinematic lighting, beautiful aesthetic, glossy, 9:16`
  （四个空泛词，模型渲成「随便一个好看妹子在沙发上」，没记忆点）
- ✅ `[🔒CHAR] sitting still on a low couch, face lit only by a flickering TV,
  cramped studio, clothes on the floor, 35mm anamorphic, hard cold blue key,
  deep shadows, fine film grain, subtle CRT scanlines, slow push-in, 9:16`
  （同一句话，但每个词都有画面 → 有具体 vibe）

（画面 prompt 一律英文；文字/台词另起本地化，见 STEP 4）

## STEP 4 — 多语言 / 本地化

- 画面生成 prompt 永远用英文（模型对英文最稳）。
- 屏幕文字 + VO + CTA 按 STEP 0 的目标语言出；默认同时产出中文 + 英文两版，指定其他语言（如西语）就照出。
- 每条片附「文案对照表」：锚点指令字 / 反转台词 / 落点台词 / CTA，逐语言列。
  例：REVEAL A SECRET = 揭一个秘密 = REVELA UN SECRETO

## STEP 5 — 铁律（Symphony 专属）

- 字 / 品牌名分类:
  · 小字幕/caption -> 一律后期 overlay（模型渲不好：糊/跳/拼错）。
  · 大字/指令 display text（几词·粗·居中）-> 是锚点，可模型生成或设计 overlay。
  · **品牌名 / logo / 价格 / 数字 / 商品卡 / CTA -> 永远 overlay，绝不写进画面 prompt**
    （品牌名写进画面 = 模型去渲假 logo = 糊。产品只用视觉描述，见 STEP 3）。
- VO / 音效 单独列，不写进画面 prompt。
- 一镜一动作；多事件就拆镜。
- **不用空泛形容词；用 STEP 3 对照表里的具体可渲染名词**（这是「vibe 不对」的根因）。
- **🔒CHAR 锁 + 🔒LOOK 锁 逐字复制进每一镜**；有 reference/seed 就一起锁。
- 能用「声音/存在」就别上第二个 AI 人脸。

## STEP 6 — 出片前 QC

- [ ] 时长=15s（2/6/3/4s）
- [ ] 锚点每镜都在
- [ ] 第3拍≤11s·情绪曲线跟 register 对（恐怖反转 A / 软落点 B）·不血腥（品牌安全）
- [ ] **画面 prompt 里 0 个品牌名 / 价格 / 数字 / 要被读的字**（全在 overlay）← 痛点①
- [ ] **0 个空泛形容词**（cinematic/beautiful/aesthetic/glossy 都已换成具体名词）← 痛点②
- [ ] 🔒CHAR 锁 + 🔒LOOK 锁 每镜逐字一致
- [ ] 产品+品牌+价格+CTA 都走 overlay（带货）/ 氛围+品牌名 overlay（brand）
- [ ] 全AI·无真人脸·9:16
- [ ] 文字/VO 已按目标语言出（默认中英双版）；caption 走后期，大字可生成
- [ ] batch：同人物/同锚点，只换钩子+杠杆

## STEP 7 — 自我迭代 / Customization（learning loop）

维护一个配套文件 symphony-prefs.md（与 SKILL.md 同目录或记忆区）。

启动时（STEP 0 之前）：
- 先读 symphony-prefs.md。把已记录偏好作为 STEP 0 默认值预填，
  只问尚未记录或本次可能不同的项（语言/产品/promo 通常每次确认）。

过程中（捕捉信号）：
- 用户直接采纳 / 说"用这个" / 几乎不改 -> 当前做法 +1（巩固为默认）。
- 用户反复改同一处（总把 VO 改短、总删字幕、总要更猛 hook）
  -> 把"改后版本"升级为新默认，并记下规则。
- 明确指令（"no captions""more energetic""中英双版""禁用某词"）-> 直接写成 durable rule。

结束时（写回）：
- 追加一条 session 记录：日期 / 选了哪些 intake / 接受 or 改了什么 / 新增规则。
- 每累计若干条 consolidate：合并重复、删过时、把高频偏好提到顶部。
- 冲突以最近一次明确指令为准；保留 changelog 可回退。
- 永远不要把一次性临时改动当永久规则（除非重复≥2次或用户明说"以后都这样"）。

symphony-prefs.md 模板：
  # symphony-prefs（用户偏好记忆 · 越用越准）
  ## DEFAULTS（高频偏好，置顶，STEP 0 自动预填）
  - 语言: [如 中英双版]
  - 视频类型默认: [带货 / brand]
  - 偏好 hook: [如 (a) 断电感 / (e) UGC]
  - register: [cinematic / UGC]
  - 字幕: [默认无 caption，仅大字 + 商品卡]
  - VO 风格: [如 短、energetic]
  - 常用品牌/产品语境: [如 Gap]
  - 禁用: [词/做法]
  ## RULES（从反复编辑里学到的硬规则）
  - [日期] [规则]，依据: [出现次数/明确指令]
  ## CHANGELOG（每次 session 一条，可回退）
  - [日期] intake=[...] | 接受/改动=[...] | 新增规则=[...]

## 商业化杠杆库（CTA 处替换）

价格反转 / 限时倒计时（DROP ENDS IN）/ 折扣（50% OFF）/ 链接（…link?）/ 社证·同款 / 上新

## EXAMPLES (few-shot reference — keep at end of file)

### Example A — Cinematic SHOPPABLE hero (EN + 中文)

Intake: Language = EN + 中文 · Type = Shoppable · Hook = (b) the screen speaks ·
Register = Cinematic · Product = Gap denim corset top · Anchor = Screen Time electric-blue card ·
Scope = single · Text = no captions, large command text only.

Shared spec:
- 人物: deep brown skin, long dark wavy hair, ~28, effortless; AI-generated, synthetic, not a real person
- 产品: Gap medium-wash denim corset tank, structured bodice, sweetheart neckline, peplum hem
- 价格: $XX (confirm)
- 锚点: full-frame electric-blue card + white bold command text + waveform + CRT scanlines
- 音频: build = sub-bass drone/glitch + demonic voice -> reversal = hard silence -> bright pop
- 约束: 9:16 · 15s · all-AI no real face · reversal <=11s, stylized horror

Beats (shot/reverse: TV blue card <-> her):
- HOOK 0-2s | prompt: AI-generated woman (deep brown skin, long dark wavy hair) in a Gap medium-wash denim corset top, lounging on a couch in a dark stylish apartment at night facing a large TV, the TV flickers, cinematic fashion-film lighting, glossy grade, slow push-in, 9:16 | text: - | audio: quiet -> low bass hit | trans: -
- BUILD 2-9s | prompt: full-frame saturated electric-blue screen on the TV, white bold uppercase text, white waveform pulsing, CRT scanlines / cut to her face hard-lit cold blue, slow push-in / cut back as text glitches | text (sequential, large): I SEE YOU -> I KNOW WHAT YOU'RE HIDING -> REVEAL A SECRET | audio: demonic "Reveal... a secret..." + drone + heartbeat | trans: glitch
- REVERSAL 9-11s | prompt: her face terror -> confusion -> relieved laugh | text: - | audio: voice "...where did you get that top." -> record-scratch / hard silence | trans: -
- CTA 11-15s | prompt: the blue card morphs into a clean shopping UI, hero close-up of the corset | text (overlay): REVEAL A SECRET -> SECRET REVEALED check -> card: GAP Denim Corset Top · $XX · Shop Now; waveform -> shop bar | audio: lead "...it's Gap." + bright pop | trans: -

文案对照表:
- 锚点: REVEAL A SECRET = 揭一个秘密
- 反转: "...where did you get that top." = "...你这件哪买的？"
- 落点: "...it's Gap." = "...是 Gap。"
- CTA: Shop Now = 立即选购

### Example B — UGC creator (energetic, Danielle, EN)

Intake: Language = EN · Type = Shoppable · Hook = (e) UGC "I found them" · Register = UGC ·
Product = Gap Low Slung Extra Baggy Jeans ($89.95 -> $44, 50% off) · Anchor = Screen Time blue-card flash ·
Scope = single · Text = no captions (VO only) + product tag.

Prompt (creator setup): AI-generated young woman, excited and fast-talking, casual at-home selfie, natural window light, lived-in bedroom, handheld, authentic UGC look, 9:16.
- 0-2s | bursts in, points at camera | VO: "If you're watching Screen Time - STOP scrolling, I found Danielle's jeans!"
- 2-6s | cut to her in the baggy jeans, spin, denim swinging | VO: "You know the ones from that creepy dinner-party episode? I FOUND them."
- 6-11s | close-ups, tugs the waist, shows the wide leg | VO: "They're Gap - Low Slung Extra Baggy - and they're LITERALLY half off right now!"
- 11-15s | blue-card flash: SECRET REVEALED check -> tag: GAP · $89.95 $44 · Shop Now | VO: "Go go go before they're gone - you did NOT hear it from me!"

### Example C — Cinematic hero, SPANISH (localization demo)

Same cinematic structure as Example A; visual prompts stay English, text + VO in Spanish.
- 锚点字: TE VEO -> SE LO QUE ESCONDES -> REVELA UN SECRETO
- 反转: "...donde conseguiste ese top?"
- 落点: "...es de Gap."
- CTA: COMPRA YA
(Optional scarcity tag: LA OFERTA TERMINA EN 00:05:00)
