<div align="center">

[🇺🇸 EN](README.en.md) · [**🇨🇳 简中**](README.zh-CN.md) · [🇯🇵 日本語](README.ja.md) · [🇰🇷 한국어](README.ko.md) · [🇫🇷 FR](README.fr.md) · [🇧🇷 PT-BR](README.pt-BR.md) · [🇹🇷 TR](README.tr.md) · [🇮🇩 ID](README.id.md)

# 🎬 3D Minecraft Video Director (我的世界 3D 视频导演)

**将任何脚本、脑洞或游戏故事，转化为专为 Shorts、TikTok 及长视频打造的 3D《我的世界》(Minecraft) 爆款动画与分镜提示词。**

[![GitHub Stars](https://img.shields.io/github/stars/kaomei/minecraft-video-director?style=flat-square)](https://github.com/kaomei/minecraft-video-director/stargazers)
![MIT License](https://img.shields.io/badge/License-MIT-16a34a?style=flat-square)

从一个话题、一段剧情冲突或一份脚本开始，基于 **5 段心跳叙事引擎** 与 **5 层提示词架构**，自动编排体素场景、角色骨骼动作、镜头调度、原生音效与动力学字幕，生成可直接在各大 AI 视频生成模型（Gemini Omni Flash、Runway Gen-3、Sora、Veo、Kling）中渲染的工业级提示词。

**⚡ 100% 免费开源。无需昂贵动捕设备，无需每月 $50 订阅费，几分钟内即可完成专业级 3D 体素动画导演。**

三大核心画风：**经典方块冒险 (Style M1)、表情动画喜剧 (Style M2)、赛博动作传奇 (Style M3)**，专为不露脸频道、游戏短剧与动画创作者量身定制。

</div>

---

<table width="100%">
<tr>
<td width="33%" align="center">
<strong>Style M1 · 经典方块冒险</strong><br>
<em>纯正 Minecraft 设定 / 史蒂夫与苦力怕 / 主世界原木圆石 / 过肩对峙</em>
</td>
<td width="33%" align="center">
<strong>Style M2 · 表情动画喜剧</strong><br>
<em>Maizen/Aphmau 风格 / 平滑弯曲肢体 / 3D发型与立体眉嘴 / 顶部弹跳字幕</em>
</td>
<td width="33%" align="center">
<strong>Style M3 · 赛博动作传奇</strong><br>
<em>Batworld 赛博风 / BatPunkGirl / 自发光青色瞳孔与能量狙击步枪 / 荷兰角仰拍</em>
</td>
</tr>
</table>

<div align="center">

[快速上手](#快速上手与操作指令) · [三大核心画风详解](#三大核心画风详解与提示词实战) · [双阶段导演工作流](#双阶段导演工作流契约) · [高完播心跳叙事引擎](#1-5-段高完播心跳叙事引擎-the-5-stage-heartbeat-engine) · [封面与发布工具包](#高点击率封面与发布工具包) · [常见问题 (FAQ)](#常见问题解答-faq)

</div>

---

## 🌟 什么是「我的世界 3D 视频导演」？

**我的世界 3D 视频导演 (3D Minecraft Video Director)** 是一款面向内容创作者、游戏短剧团队以及不露脸 YouTube/TikTok 频道的全流程自主 AI 导演系统。过去，制作一部高质量的 Minecraft 3D 动画往往需要复杂的 Blender 建模绑定、繁重的逐帧关键帧调节，或者面对 AI 视频生成时角色变形、场景漂移的困扰。

本系统将专业电影级导演思维全面工程化，内置严格的 **双阶段导演工作流契约**：
1. **Phase A · 导演分镜提案 (Director's Storyboard Proposal)**：通过 5 段高完播心跳叙事引擎构建剧情张力，锁定角色体素 DNA、配音音色与 BGM 弧线，输出含 9 列参数的精细分镜规划表。
2. **强制暂停与确认门 (User Approval Gate)**：提案生成后严格暂停，等待创作者审核确认，绝不越权抢跑。
3. **Phase B · 独立 5 层工业级生片提示词 (Standalone 5-Tier Production Prompts)**：一键输出 N 个相互解耦、即拷即用的独立提示词，精准划分 `[0–3s]`、`[3–7s]`、`[7–10s]` 动作时序，绑定纯英文旁白语音锁，并附带标准化反瑕疵负向提示词块。

---

## 🎨 三大核心画风矩阵

系统提供经大量真实扩散模型验证的三大 3D Minecraft 视觉风格：

| 风格维度 | Style M1 · 经典方块冒险 | Style M2 · 表情动画喜剧 | Style M3 · 赛博动作传奇 |
|---|---|---|---|
| **叙事基调** | 怀旧原版生存、怪物危机对峙、极端机制极限自救、守卫村庄。 | 快节奏爆笑短剧、同居搞笑、宠物捣蛋、抢蛋糕荒诞闹剧 (Maizen / Aphmau 风格)。 | 高燃科幻动作、红石科技谍战、都市英雄对决、暗夜基地潜入。 |
| **主角阵容** | 经典史蒂夫 (青色短袖、深蓝牛仔裤) 与苦力怕 (石灰绿杂色像素)。 | JJ / 动画少年 (青粉条纹连帽衫) 与黑白燕尾服猫搭档。 | BatPunkGirl (粉黄拼色立体双马尾、黑西装外搭、红黑格衬衫腰系)。 |
| **骨骼与绑定** | 严格 90° 经典硬质铰链旋转轴，纯正 8×8×8 体素头身。 | 平滑可弯曲肘膝关节 (双四元数变形骨骼，无破面裂缝)，3D 挤出立体发型 (0.5–1.0 体素)。 | 战术机动绑定，立体五角星发卡，定制 3D 体素能量狙击步枪。 |
| **场景环境** | 严格 1 米网格，去皮橡木原木、苔石地基、平原/针叶林主世界生态。 | 温馨室内体素卧室、米黄壁纸、抛光橡木地板、蛋糕方块道具。 | 赛博体素红砖雨巷、石英地砖、铁质消防梯、真实感阴沉雨雾。 |
| **光影与材质** | Complementary 光影美学，正午高光日光或暖色火把光晕，光追级接触阴影。 | 柔和工作室环境光遮蔽 (AO)，暖色主光与边缘高光，浅景深虚化。 | 高对比霓虹暗黑风，青色与荧光绿自发光辉光，湿润反光方块。 |
| **必用机位** | 过肩对峙镜头 (OTS Standoff，35mm 镜头，20°–25° 俯角)。 | 表情喜剧中景 (50mm 镜头) + 急速推近特写 (4 帧变焦推至 85mm)。 | 荷兰角英雄仰拍镜头 (Dramatic Dutch Hero，24mm 广角，15°–25° 倾斜构图)。 |

---

## 📐 核心导演机制与能力

<a id="1-5-段高完播心跳叙事引擎-the-5-stage-heartbeat-engine"></a>
### 1. 5 段高完播心跳叙事引擎 (The 5-Stage Heartbeat Engine)
短视频完播率的核心在于节奏掌控。系统严格遵循心理学递进模型，确保观众停留率超越 60%：

```
[Stage 1: 黄金 3 秒钩子 (0–3s)] ──► [Stage 2: 颠覆常规预期 (3–10s)] ──► [Stage 3: 危机与冲突升级 (10–20s)]
                                                                                                 │
[Stage 5: 价值升华与互动讨论 (25–30s)] ◄── [Stage 4: 核心高潮反转 / 闹剧引爆 (20–25s)] ◄┘
```

- **Stage 1 · 黄金 3 秒钩子 (0–3s)**：直接切入危机发生瞬间或声音引子（苦力怕嘶嘶倒计时 `ssssss...`、猫爪拍翻药水瓶的碎裂声、能量枪充能蜂鸣），彻底杜绝拖沓片头。
- **Stage 2 · 颠覆常规预期 (3–10s)**：常规游戏常识或自救套路突然失效（如：落地水变成倒出岩浆、搭泥土柱逃生时头顶撞上天花板）。
- **Stage 3 · 危机与冲突升级 (10–20s)**：外部威胁呈几何级数扩大，敌对生物增援围堵，红石连锁陷阱坍塌。
- **Stage 4 · 核心高潮反转 / 闹剧引爆 (20–25s)**：情节在最高张力点瞬间释放，产生剧烈滑稽爆笑或高燃战术终结。
- **Stage 5 · 价值升华与互动讨论 (25–30s)**：幽默总结或哲理感悟，结尾抛出极具争论性的互动问题引导评论区狂欢。

### 2. 5 大必用电影感镜头调度 (The 5 Mandatory Cinematic Shots)
1. **荷兰角英雄仰拍镜头 (Dramatic Dutch Hero)**：24mm 广角，膝部低机位，向上仰拍 25°–35°，伴随 5°–10° 荷兰角画面倾斜，呈现英雄抗争与视觉压迫感。
2. **过肩对峙镜头 (OTS Standoff)**：35mm 镜头，越过前景角色肩膀后方 0.5 米，俯角对峙正前方敌对生物。
3. **表情喜剧中景 (Expressive Comedy Medium)**：50mm 人像镜头，腰部以上半身构图，背景轻微虚化，凸显面部方块微表情。
4. **急速推近特写 (Rapid Punch-In)**：4 帧内瞬间冲击变焦至 85mm 面部特写，配合重音音效放大惊恐或出丑反应。
5. **等轴战术鸟瞰镜头 (Isometric Tactical Bird's-Eye)**：45° 高空俯视长焦压缩视野，全局清晰呈现地形、红石电路与怪物寻路走位。

### 3. 体素网格与角色骨骼绑定规则
- **严格 1 米体素对齐**：所有建筑与环境严格契合 Minecraft 标准立方体方块，严禁出现非网格平滑曲面或非体素球体。
- **16×16 最近邻像素材质**：保持原生像素颗粒感，坚决禁用双线性模糊滤波与写实皮肤贴图。
- **3D 挤出立体几何**：角色刘海、连帽衫领口、西装下摆、腰间衬衫等外层部件均挤出 0.5 至 1.0 个体素厚度，形成丰富层次。
- **面部立体表情系统**：3D 立体矩形眉毛控制怒喜悲惊，凹陷式 3D 口腔精确对应各发音口型 (`REST`, `AA`, `EE`, `OO`, `MM`, `CRINGE`)。
- **自发光通道**：瞳孔、能量武器导轨与红石微粒具备真实发光 Bloom 属性。

### 4. 双画幅节奏与动力学字幕规范
- **竖屏 9:16 (YouTube Shorts / 抖音 / TikTok / 快手)**:
  - 视觉剪辑频率：每 1.5 至 2.5 秒一次镜头或焦点变化。
  - 10 秒提示词微节奏切片：`[0–3s]`、`[3–7s]`、`[7–10s]`。
  - 字幕安全区：位于顶部三分之一 (`y = 18%–30%`)，避开底部账号名、音乐浮窗与交互按钮。
  - 字体与动效：**Lilita One** 或 **Montserrat Black** 超粗体，纯白填充配合 8–12px 纯黑外边框，随重点词弹跳缩放。
- **横屏 16:9 (长视频 / 电影感 Widescreen)**:
  - 节奏：每 3.0 至 5.0 秒一个镜头，注重宏大体素景观展现。
  - 字幕安全区：常规底部居中 (`y = 80%–88%`)。

### 5. 声音连续性与 Minecraft 原生音效
- 每 10 秒片段台词量严格控制在 **18–25 个英文单词**，前后各预留 0.4 秒音频缓冲。
- 视频全程锁定统一的配音角色音色配置（音色、年龄、口音、语速）。
- 提示词中强制声明：`Audio voiceover only, strictly no speech bubbles, no dialogue boxes`（仅限音频旁白，严禁画面出现对话气泡或文字框）。
- 关键帧精准触发 Minecraft 原生音效（苦力怕引信声、猫叫喵呜/呼噜声、木门吱呀声、活塞推拉声、TNT 轰鸣）。

---

<a id="双阶段导演工作流契约"></a>
## 🎬 双阶段导演工作流契约

```
[创作者输入创意] ──► [启动设置门] ──► [Phase A: 导演分镜提案]
                                               │
                                               ▼
                                  [强制暂停：创作者审核确认门]
                                               │ (已批准)
                                               ▼
                             [Phase B: 独立 5 层工业提示词] ──► [发布元数据包]
```

### 启动设置门 (Setup Gate)
在规划前确认 4 个核心要素：
1. **故事创意**: 游戏经历、趣闻梗、短剧剧情或解说脚本。
2. **画幅规格**: `9:16` (竖屏短片) 或 `16:9` (横屏电影感)。
3. **成片时长**: 10 秒倍数（`30s` = 3 个片段，`60s` = 6 个片段）。
4. **视觉风格**: `Style M1`、`Style M2` 或 `Style M3`。

### Phase A: 导演分镜提案
交付完整立体的分镜蓝图，包含：
- **项目元数据头**: 工作标题、核心主题、画幅、时长、画风编号、角色列表、锁定配音档案、场景光影与 BGM 情绪弧线。
- **5 段心跳大纲**: 标注各阶段的情绪起伏。
- **9 列逐镜头分镜规划表**: 镜头 ID、时间戳、叙事阶段、体素环境设定、角色骨骼走位、运镜调度、英文旁白台词 (18–25词)、动力学字幕设计、音效与配乐。
- **片段连续性衔接器**: 空间锚点、运动矢量与音频过渡桥梁。

### 强制暂停门 (Explicit Approval Gate)
**执行彻底暂停。** 导演绝不未经确认直接输出生片提示词，等待创作者审查修改或确认放行。

### Phase B: 独立 5 层工业级生片提示词
输出 N 个相互解耦、规范统一的生片提示词：
- `[ENVIRONMENT & BIOME]`: 体素方块构成、维度、生态光影、大气特效。
- `[CHARACTER RIG & VISUAL ANCHOR]`: 3D 体素人体工学、服装材质、立体挤出层、面部表情口型。
- `[CAMERA CHOREOGRAPHY]`: 镜头焦距、拍摄高度、机位倾角与平移运动。
- `[ACTION BLOCKING]`: 精准划分为 `[0–3s]`、`[3–7s]`、`[7–10s]` 动作推进。
- `[RENDER & LIGHTING]`: 光追光影渲染器、反弹光照、自然色彩描述（禁止十六进制色号）。
- `[AUDIO & VOICEOVER]`: 纯英文旁白文本，附带纯音频声明。
- `[NEGATIVE CONSTRAINTS]`: 标准化反瑕疵负向词块。

---

<a id="快速上手与操作指令"></a>
## 🧭 快速上手与操作指令

### 第一步：安装 Skill
向你的 AI 编程助手（Codex、Claude Code、Cursor、Antigravity）发送以下指令：

```text
帮我安装这个 3D 我的世界视频导演 Skill：
https://github.com/kaomei/minecraft-video-director

安装成功后，立即读取已安装的 SKILL.md，
向我介绍 3D 我的世界视频导演的三大核心画风（Style M1 经典冒险、Style M2 表情喜剧、Style M3 赛博传奇）以及双阶段工作流契约；
根据我的输入创意，提示我确认画幅（9:16 或 16:9）、时长（10秒倍数）与画风，并为我输出第一版 Phase A 导演分镜提案。
```

### 第二步：一键启动不同画风项目

#### 1. 经典方块冒险 (Style M1)
```text
使用 3D 我的世界视频导演，制作一部 Style M1 · 经典方块冒险 短片：
- 主题：一名玩家试图在天黑前搭好泥土避难所，却意外遭遇苦力怕蹲守门后，展开了一场极限自救博弈。
- 画幅：竖屏 9:16（YouTube Shorts / 抖音）
- 时长：30 秒（对应 3 个 10 秒片段）
请先输出 Phase A 导演分镜提案并等待我的审核。
```

#### 2. 表情动画喜剧 (Style M2)
```text
使用 3D 我的世界视频导演，制作一部 Style M2 · 表情动画喜剧 短片：
- 主题：JJ 刚烤好完美的生日蛋糕，贪玩的黑白燕尾服猫却踩中了红石压力板连环机关。
- 画幅：竖屏 9:16（YouTube Shorts / TikTok）
- 时长：30 秒（3 个片段）
请包含顶部动力学弹跳字幕与急速推近特写镜头。输出 Phase A 并等待我确认。
```

#### 3. 赛博动作传奇 (Style M3)
```text
使用 3D 我的世界视频导演，制作一部 Style M3 · 赛博动作传奇 短片：
- 主题：BatPunkGirl 潜入非法红石集团的暗夜红砖雨巷，夺回高能等离子能量核心。
- 画幅：横屏 16:9（电影感宽屏）
- 时长：30 秒（3 个片段）
强化荷兰角英雄仰拍镜头、自发光青色瞳孔与霓虹雨滴反射效果。先出 Phase A 提案。
```

---

<a id="三大核心画风详解与提示词实战"></a>
## 🎨 三大核心画风详解与提示词实战

### Style M1: 经典方块冒险 (Classic Voxel Adventure)
- **核心角色**: 史蒂夫 (Steve) 经典四方体素人设，青色短袖，深蓝裤子；苦力怕 (Creeper) 石灰绿斑驳像素皮，四只方块短足。
- **环境规范**: 严格 1 米体素网格，去皮橡木原木支撑柱，苔藓圆石地基，橡木木板墙体，翠绿草方块。
- **镜头语言**: 过肩对峙镜头 (OTS Standoff) 结合 3/4 俯视大视角。
- **提示词范例 (Clip 1 of 3)**:
```text
[STYLE]: 3D Minecraft animation, Style M1 Classic Voxel Adventure, 9:16 vertical frame.
[ENVIRONMENT & BIOME]: Overworld Plains biome at twilight, strict 1-meter cubic grid architecture. Rustic cabin constructed from stripped oak logs and mossy cobblestone blocks. Warm flickering torch mounted on oak plank wall casting amber volumetric glow.
[CHARACTER RIG & VISUAL ANCHOR]: Canonical 3D Steve voxel rig (8x8x8 head, 8x12x4 torso, 4x12x4 limbs), cyan short-sleeve shirt, dark indigo denim trousers. Rigid hinge pivots at shoulders and hips. In foreground doorway stands a classic Creeper mob with mottled lime-green pixel texture and recessed black facial cavity.
[CAMERA CHOREOGRAPHY]: Over-the-Shoulder (OTS) Standoff shot. 35mm lens positioned 0.5 meters behind Steve's right shoulder at eye level plus 0.3 meters, looking downward at a 20-degree angle toward the encroaching Creeper.
[ACTION BLOCKING]:
[0-3s]: Steve reaches for wooden door handle; sudden green pixel mass enters frame threshold.
[3-7s]: Steve recoils back one block, arms raising into defensive stance; Creeper begins subtle pneumatic puff expansion.
[7-10s]: High-contrast shadow deepens; Steve pivots toward craft bench as fuse sparks emit from Creeper.
[RENDER & LIGHTING]: Blender Cycles voxel aesthetic, Complementary Shaders tone mapping. High-key amber torchlight contrasting against deep twilight indigo skybox. Ray-traced ambient occlusion.
[AUDIO & VOICEOVER]:
"Spoken dialogue (Steve): I only needed ten seconds to shut the door... but this creeper had other plans."
Audio voiceover only, strictly no speech bubbles, no dialogue boxes. Native SFX: Creeper fuse hiss ssssss at 00:06.
[NEGATIVE CONSTRAINTS]: Strictly 3D Minecraft voxel aesthetic; no 2D line figures, no 2D sketch lines, no flat unshaded illustrations, no non-voxel spheres, no wireframe limbs, no photorealistic human skin, no blurry textures.
```

### Style M2: 表情动画喜剧 (Expressive Character Comedy)
- **核心角色**: JJ 动画少年，双色条纹连帽衫，3D 挤出立体刘海发型，可旋转立体眉毛，凹陷式 3D 口腔（支持 AA、EE、OO、CRINGE 夸张口型）；燕尾服黑白猫。平滑可弯曲肘膝关节。
- **环境规范**: 温馨室内体素卧室，米黄壁纸，抛光橡木地板，薄荷绿衣柜，地面陶瓷餐盘。
- **镜头语言**: 表情喜剧中景 (Expressive Comedy Medium) 与 4 帧急速推近特写 (Rapid Punch-In)。
- **提示词范例 (Clip 1 of 3)**:
```text
[STYLE]: 3D Minecraft animation, Style M2 Expressive Character Comedy, 9:16 vertical aspect ratio.
[ENVIRONMENT & BIOME]: Cozy indoor domestic bedroom built from smooth oak wood planks and pastel cream wallpaper voxels. Warm polished oak floorboards, mint-green bedside table holding a white frosted cake block.
[CHARACTER RIG & VISUAL ANCHOR]: Stylized animated boy (JJ) with advanced bendable deforming joints (smooth dual-quaternion elbow/knee flex, no tearing). 3D extruded layered hair (0.8 voxels thick), angled expressive 3D eyebrows, recessed mouth cavity showing AA shock viseme. Wearing vibrant teal and magenta striped knit sweater. Beside him sits a sleek black tuxedo cat with white bib and paws.
[CAMERA CHOREOGRAPHY]: Expressive Comedy Medium shot (50mm lens, waist-up framing) for 3 seconds, followed by an instantaneous 4-frame Rapid Punch-In crash zoom to an 85mm extreme close-up on JJ's terrified face.
[ACTION BLOCKING]:
[0-3s]: JJ proudly admires the completed birthday cake block, hands on hips with beaming smile.
[3-7s]: Tuxedo cat swats paw mischievously; cake block wobbles precariously over the table edge.
[7-10s]: Instant crash zoom into JJ's face: jaw drops into huge rectangular AA viseme, hands slap cheeks in cartoon panic.
[RENDER & LIGHTING]: Soft studio ambient occlusion, warm directional key light from upper-left window, gentle golden rim light outlining character hair geometry. Ray-traced bounce light.
[AUDIO & VOICEOVER]:
"Spoken dialogue (Narrator): Rule number one of living with a Minecraft cat: never let your guard down around cake."
Audio voiceover only, strictly no speech bubbles, no dialogue boxes. Kinetic subtitles: UPPER-THIRD safe zone in Lilita One bold font with 10px black stroke. SFX: Cat playful meow at 00:04, dramatic orchestral brass hit on snap zoom at 00:07.
[NEGATIVE CONSTRAINTS]: Strictly 3D Minecraft voxel aesthetic; no 2D line figures, no 2D sketch lines, no flat unshaded illustrations, no non-voxel spheres, no wireframe limbs, no photorealistic skin, no blurry textures.
```

### Style M3: 赛博动作传奇 (Cyberpunk Action Parable)
- **核心角色**: BatPunkGirl，粉黄拼色立体双马尾，五角星发卡，黑色修身西装内搭暗红衬衫，腰间系红黑格法兰绒衬衫；高对比自发光青色瞳孔；手持 3D 体素能量狙击步枪。
- **环境规范**: 赛博体素红砖雨巷，浅灰石英地砖，黑色铁质消防梯，真实感阴沉天空，雨滴地面粒子与体积雾气。
- **镜头语言**: 荷兰角英雄仰拍镜头 (Dramatic Dutch Hero Shot)，24mm 广角，15°–25° 倾斜构图，低机位对角线上仰。
- **提示词范例 (Clip 1 of 3)**:
```text
[STYLE]: 3D Minecraft animation, Style M3 Cyberpunk Action Parable, 16:9 widescreen format.
[ENVIRONMENT & BIOME]: Cyberpunk voxel urban alley constructed from weathered red brick masonry and smooth quartz pavers. Overhead black iron fire escapes with neon redstone conduit cables pulsing bright crimson. Dark overcast sky with volumetric neon rain mist and reflective puddle blocks on ground.
[CHARACTER RIG & VISUAL ANCHOR]: BatPunkGirl custom 3D voxel anime-cyberpunk rig. Volumetric split-dye hair (left side pastel magenta, right side platinum blonde) with 3D yellow star hairpin. Fitted matte-black tailored blazer, tied red flannel shirt wrapped around waist, denim shorts. Glowing cyan emissive irises. Holding customized black voxel energy rifle with pulsing lime-green plasma rail.
[CAMERA CHOREOGRAPHY]: Dramatic Dutch Hero shot. 24mm wide-angle lens positioned at knee height (0.4m above wet pavement), tilting upward at 30 degrees with an 8-degree Dutch roll creating an aggressive diagonal perspective.
[ACTION BLOCKING]:
[0-3s]: BatPunkGirl strides forward across wet quartz pavers, glowing cyan eyes scanning the upper rooftops.
[3-7s]: She smoothly raises the energy rifle into firing shoulder mount; lime-green plasma rail powers up with rhythmic pulse.
[7-10s]: Lens flare catches the energy core as she locks sights on a shadowy target perched on the iron catwalk above.
[RENDER & LIGHTING]: High-contrast cyberpunk neon noir. Emissive cyan bloom from eyes and rifle casting reflections onto wet street blocks. Strong magenta back rim light, deep cast shadows, ray-traced reflections.
[AUDIO & VOICEOVER]:
"Spoken dialogue (BatPunkGirl): In this sector, the redstone doesn't sleep... and neither do I."
Audio voiceover only, strictly no speech bubbles, no dialogue boxes. Native SFX: Heavy combat boots splashing in voxel puddles at 00:01, high-pitched energy rifle capacitor whine at 00:05.
[NEGATIVE CONSTRAINTS]: Strictly 3D Minecraft voxel aesthetic; no 2D line figures, no 2D sketch lines, no flat unshaded illustrations, no non-voxel spheres, no wireframe limbs, no photorealistic skin, no blurry textures.
```

---

<a id="高点击率封面与发布工具包"></a>
## 🖼️ 高点击率封面与发布工具包

在 Phase B 提示词生成完毕后，系统将主动提供一整套高完播率发布包装套件：

1. **3D 封面生成提示词**: 符合扩散模型审美的完整提示词，融合悬殊体型/战力冲突、极限微表情或赛博对角线视觉引导，支持 9:16 与 16:9 构图。
2. **5 套高好奇心缺口标题**:
   - *极限生还型*: 《绝境极限！我只用一把木铲在 100 只苦力怕中活了下来！》
   - *规则反转破戒型*: 《下界生存第一法则：凌晨千万别看这个方向……》
   - *禁忌合成解密型*: 《官方紧急删除的禁忌合成表，究竟隐藏了什么？》
   - *宠物背叛闹剧型*: 《我以为它只是只普通猫，直到它踩动了红石引线！》
   - *极限实验反差型*: 《如果把 1000 只苦力怕关进透明玻璃房会怎样？》
3. **SEO 描述与时间戳章节**: 自动提取视频剧情挂钩点、匹配 5 阶段心跳的大纲时间戳，以及 15–20 个平台高频搜索标签。
4. **置顶互动评论设计**: 抛出挑动观众站队讨论的话题，引爆自然流量池。
5. **发布前移动端风控清单**: 逐项核验安全区遮挡、100px 极小图识别度、角色体素一致性与版权合规。

---

## 📚 模块化参考文档导引

所有系统规则均细分存储于 `references/` 目录中：

| 参考规范文件 | 核心职责与技术领域 |
|---|---|
| `SKILL.md` | 系统主入口、两阶段契约、参数启动门、心跳引擎总纲。 |
| `style-catalog.md` | 三大画风 (Style M1/M2/M3) 的官方定义、角色 DNA 锚点与实测提示词模板。 |
| `getting-started.md` | 创作者上手指南、实战流程说明与即拷即用的实操指令。 |
| `omni-flash-prompt-contract.md` | 5 层生片提示词规范、反瑕疵负向词块及主流扩散模型适配指南。 |
| `storyboard-template.md` | 9 列逐镜头分镜表格结构、台词字数预算与镜头衔接器规范。 |
| `voice-continuity.md` | 角色配音音色档案、Minecraft 原生音效库与 BGM 情绪曲线设计。 |
| `thumbnail-publishing-kit.md` | 3D 封面构图法则、移动端安全区设计、5 套标题生成公式与元数据规范。 |
| `mode-execution-boundaries.md` | 导演运行边界、强制暂停门执行准则与反违规审查标准。 |

---

<a id="常见问题解答-faq"></a>
## ❓ 常见问题解答 (FAQ)

### Q1. 本项目是否 100% 免费开源？是否有隐藏订阅费？
**是的，完全免费开源。** 本项目基于宽松友好的 MIT 开源许可证。没有订阅门槛，没有隐藏收费。你唯一需要承担的成本，是在使用第三方商业视频大模型（如 Google Gemini、Runway、OpenAI 等）生成视频时向其官方平台支付的 API 调用费用。

### Q2. 如何保证 3D 角色在不同镜头片段中保持外貌一致性？
系统内置了 **角色 DNA 锁定机制 (Character Rig DNA Lock)**。在每个 10 秒提示词的 Tier 2 `[CHARACTER RIG & VISUAL ANCHOR]` 中，都会完整复述角色的 3D 挤出层尺寸、皮肤特征、服装颜色与骨骼约束，迫使视频扩散模型在连续镜头中保持角色长相、服装与配饰严格统一。

### Q3. 生成的提示词适配哪些视频生成模型？
经过精心工程化测试，提示词对 **Gemini Omni Flash、Sora、Runway Gen-3 Alpha、Kling (可灵)、Luma Dream Machine 与 Hailuo (海螺)** 均具备极高的解析度与服从性。5 层架构将环境、角色、镜头与动作明确解耦，极大降低了模型混淆概率。

### Q4. 手头只有粗糙的想法或没有完整剧本，能直接用吗？
**完全可以。** 你只需输入一句话点子或一个游戏中的有趣遭遇，系统的 5 段高完播心跳叙事引擎就会自动将其扩写为包含起承转合、时间戳分配、台词配音与分镜头调度的完整工业级脚本。

### Q5. 为什么生成的视频完播率更高？
本系统摒弃了所有拖沓无聊的常规开场，每个脚本严格执行 **Stage 1 黄金 3 秒钩子**，开篇即是冲突与悬念；镜头切换频率维持在 1.5–2.5 秒，配合顶部三分之一动力学弹跳字幕，即便观众在静音环境下滑动信息流也能瞬间被牢牢吸引。

### Q6. 生成的视频能否在 YouTube 和 TikTok 上开通收益变现？
**完全可以。** 使用本导演系统制作的视频拥有完全原创的剧本设计、独特的镜头编排、个性化配音与节奏掌控，完全符合 YouTube 合作伙伴计划 (YPP) 及 TikTok 创作者基金对于“高价值原创视听内容”的审核标准。

### Q7. 我需要懂 Blender 3D 建模或购买昂贵的独立显卡吗？
**完全不需要。** 所有繁琐的几何构建与镜头运镜均被封装为高级自然语言指令。你可以在任何普通的轻薄办公本甚至智能手机上运行本系统并完成分镜导演，生片渲染均由云端 AI 模型完成。

---

## 🗺️ 路线图与社区生态

- [x] **1,000 Stars**: 正式发布 3D 我的世界视频导演，推出 Style M1、M2、M3 与 5 层提示词规范。
- [x] **3,000 Stars**: 发布 5 段高完播心跳叙事引擎与顶部动力学弹跳字幕标准。
- [ ] **5,000 Stars**:
  - 新增三大生物群系扩展包：下界堡垒探险 (Nether Fortress)、幽匿深渊与监守者遭遇战 (Deep Dark / Warden)、末地维度决战 (The End)。
  - 推出专为 YouTube Shorts 与 TikTok 定制的一键批量分镜生成套件。
- [ ] **7,500 Stars**:
  - 建立包含 1,000+ 条爆款 Minecraft 叙事模板的提示词库。
  - 整理 200+ 款经过版权验证的 Minecraft 原生音效与环境音轨合集。
- [ ] **10,000 Stars**:
  - 推出官方一体化 3D Minecraft 网页端导演工作台 (Web Director Studio)。

---

## 🤝 贡献与社区参与

欢迎全球创作者与开发者加入！无论是设计新的体素生物群系、优化分镜镜头调度，还是分享你的实测优质提示词：
1. Fork 本仓库。
2. 创建特性分支 (`git checkout -b feature/nether-fortress-pack`)。
3. 提交你的修改 (`git commit -m 'Add Nether Fortress cinematic style'`)。
4. 推送至远程分支 (`git push origin feature/nether-fortress-pack`)。
5. 提交 Pull Request。

---

## 📄 开源许可证

本项目基于 **MIT License** 开源。详情请参阅 `LICENSE` 文件。
献给全球每一位热爱《我的世界》的动画创作者与故事讲述者。
