---
name: ppt-lecture-video
description: >-
  Academic PPT/PDF → Chinese narrated 1080p lecture video → Bilibili, with multi-agent
  audio/visual/sync QA. Lab stack at /Volumes/MacSSD/Downloads/ppt-lecture-video
  (Qwen3-TTS on 4090, soft SRT, hard-cut). Use for ppt lecture video, slides to Bilibili,
  论文讲解、论文 PPT 视频、Workshop 与课程讲稿、科研口播文风、多智能体审稿审片、官方演示与正式报告的判断、章节和讲述复核,
  Neural VSF / workshop / course explanation videos, RAC-style English decks, or
  publish/replace gates. Inspired by paper-share-skills, video-production-skill,
  ppt-to-explainer-video-ffmpeg (see references/upstream-map.md).
---

# PPT Lecture Video（实验室全流程）

把公开课程 / Workshop / 论文 slides 做成**朴素逐页讲解视频**并发 B 站。  
工程根目录（默认）：`/Volumes/MacSSD/Downloads/ppt-lecture-video`

## 何时启用

- 用户要：PPT/PDF → 中文旁白视频、发/替换 B 站、C 线仿顶会 slides、发片前音画审查
- 关键词：lecture video、slides to video、Neural VSF、workshop 讲解、qa_before_publish

## 三条入口（勿混）

用户点名论文做视频时，先[查官方视频并核对实际内容](../video-en-to-zh/SKILL.md#指定论文先查官方视频)。有完整英文报告，优先译配，保留原讲的分章、图示与演示。只有官方 Demo，即使有英语解说，也另做一条分章的中文论文讲解，按原文讲清方法，演示用于对应证据。需要另做课件时从下表选入口。检索到链接本身不启动制作或发布。

需要自排画面或评审视觉效果时，参考[个人设计审美](../personal-design-taste/SKILL.md)。先按下表区分原课件与新制幻灯，不将组会模板套到已有课程或论文视频。

| 模式 | 输入 | 幻灯语言/风格 |
|---|---|---|
| **A** `from_course` | 课程 PPT + 讲义 | 保留原页 |
| **B** `from_slides` | 公开 Workshop PDF | 保留原页 |
| **C** `from_paper_ppt` | 论文 → **自建英文 PPT** | **默认仿 `08_RAC_…CVPR2023.pdf`**（白底、Times 黑标题；无黑底白字底栏、无虚线总结框；见 `references/rac-style.md`） |

旁白默认**中文**；C 线画面用**英文**即可。

## 课件里有演示视频时

自制或明确允许加注的定性对照片段用[差异区域规范](../research-dev-standards/references/qualitative-difference-regions.md)定位并同步放大。保留原始演示和未标注版本；仅有已排版的论文图或视频截图时说明人工选区，不能声称已自动计算误差。原课件复播不擅加框或裁切。

- 写稿前核对源文件。对 PDF 运行 `python3 scripts/pdf_media.py 源文件.pdf`（需 PyMuPDF），逐页检查 RichMedia、Movie、Screen、文件附件与外链，记录页码、播放区域、源文件和时长。满页白框、小播放键或有 REC 字样的页面都要查原始对象。仅有截图时如实保留，不能捏造运动。
- PDF 内嵌视频按原区域、原比例和原速播放，保留标签和公式。一页多窗要逐窗检查。按实际动作写口播，时长取动画和旁白的较长者，旁白更长时停在末帧。原生 PPTX 仍用 PowerPoint 原动画导出，勿把抽出的视频贴回静态页。
- 发布前解码最终 MP4，在每个播放区域对照源视频首、中、尾和关键动作，检查时序、裁切、白框及冻结。批量处理时在时间轴上逐帧比对区域缩略图，按源视频自身的变化核验。任一演示丢失、错位、时长不足或被静帧替代，都先修复并重验。静态页计数和仅听音频无法确认播放。

## 论文、Workshop 与课程的中文讲稿和配音

### 讲者和听众

新写、实质改稿与评审时读[科研口播文风与实例](../anti-ai-slop/references/speaking.md)。讲给有相关基础、未读这篇论文的听众。用第一人称说自己如何读图、选择和判断，团队工作归实际研究者。正式原讲译配保留讲者身份、原意和顺序。只给讲稿或只请点评时，按授权范围交付文字，不启动下面的制作流程。

先决定最值得放慢的一步，按[论文讲解的取舍](../research-video-direction/references/paper-talk-editing.md)分配篇幅。连着读相邻几页，听众应能说出上一个办法还欠什么、下一步为什么有用。平常的问候可以留下。只换题名就能移植的铺垫、照念摘要的过渡、没有依据的亲历或每页同款小结，回到原图和讲者备注重写。

开写前可对照[十四场科研报告的实例与来源](references/research-talks.md)，比较各自如何从开场进入证据。自写稿按[试讲与改稿](../research-video-direction/SKILL.md#试讲与改稿)先试听难点再批量配音，同批讲解连同关键转折与结论[横向复核](../research-video-direction/SKILL.md#同批讲解复核)。这项判断并入现有讲稿和声音复核，不替代逐页检查或发布门禁。

Workshop 与论文采用第一人称。自写稿可直接报工作和合作者，接上领域内的具体困难，或交代实验为什么这样做。短报告尽快让人看懂主要结果所需的条件，长报告给已有方法充分理由，再谈它在哪个条件下失效。没有现场转写时可根据课件改编，不虚构原话、参会经历、现场笑话或合作者身份。按已授权的发布信息要求说明改编和 AI 配音。

只有论文时，按实验设计和证据组织口播。先说明对照固定了什么，再说数据改变了哪个判断。英文标题、作者全名、单位、主图和原图注要能看清。用同一套衬线字体。保留已确认的封面布局，主图按论文原比例排版。台上只简述一作、共同一作或确认的通讯作者等人。看图顺序与细虚线强调同步，避免逐项念表。结论说清适用范围。

课程先读讲者备注。沿原来的符号和演示推进，引入变量前说清它要解决的那一步。每节有独立的学习目标和可执行练习。“中文讲解”和“动画重建版”等制作说明留在简介，不在画面上添加。科研报告与科普短片分别处理。

- 讲解步骤可以用“我”，有证据的团队工作才用“我们”。介绍引用成果时保留原作者。履历、观点、实验结果都要有课件、备注或原报告支持，不能虚构讲者的经历。
- 先把稿子念一遍。按完整意思换气，别拆人名、术语、数字和单位。用同一条明亮、自然的成年普通话男声，语速倍率 1.0，每秒汉字至少 3.6 个。回听实际成片里的外语词（特别是 SIGGRAPH）、换页前后、句首和句尾。口吃、回声、异常长停顿或杂音要定位到句子，重录后再听。
- 中文软字幕按短语切分，通常每条约 8 到 21 字。用实录语音对齐，检查词中断句、提前换行和翻页后还在说上一页的情况。图里有动作时，指向哪一处，就在动作发生时说。
- 外链打不开时记录原页码和缺失内容。能看清的截图照图讲，别描述成正在播放。跳过无内容的空白页、黑屏或播放器空框，记录变更。解码成片查纯色帧，并抽看开头、中段、结尾和所有演示。

- 在长段内部按短时间窗检查声音变化，特别复听多次换气或转折前后。基频异常只能定位疑点，实际听过才判断是否换声。识别文本正确、平均语速正常也可能突然变声。出现变声时按完整语义分段重配，对照原稿、音频、时间戳和导出文件，避免漏句、噪声或多余停顿。数据库里的字幕仍需在新 CID 逐条回读。

## 制作任务的审稿与流水线

写稿及多智能体复查先读[分工与盲审材料](../anti-ai-slop/references/talk-review.md)，通过[本片审查协议](references/qa-protocol.md)接入现有流程。每次交接写明版本和检查范围。文风审读与脚本自动检测分别留证，不能只凭软件报告认定讲稿自然。以下步骤适用于已获准的制作阶段，发布还要符合该片当前授权。

```text
intake → pages/script
  → 初读、文风、证据分开审，同批再比较各篇。主编核对并复验改稿
  → qa_stage.py --stage pre_tts          （讲稿/音色不过，禁止开 TTS）
  → TTS 前几页
  → qa_stage.py --stage spot             （读并听第 1–3 页，不过就停，不要录完全集）
  → 复听难点和跨页句，先分清文案、断句、音色和时间问题
  → TTS 剩余页
  → compose
  → qa_stage.py --stage sample           （首、中、尾页必须有音，且与当前讲稿一致）
  → qa_before_publish --strict
  → 独立初听、静音看图、声音与同步核验、原速连播，主编汇总复验
  → 在已有授权范围内 publish/replace
```

```bash
ROOT="/Volumes/MacSSD/Downloads/ppt-lecture-video"
JOB="$ROOT/jobs/<job_id>"

# TTS（4090）
ssh 4090-single "cd /mnt/data1/wangpu/projects/ppt-lecture-video && \
  /mnt/data1/wangpu/projects/VideoEng2Ch/pyvideotrans/.venv/bin/python -u \
  pipeline/tts_pages_qwen3.py --job jobs/<job_id>"

# 本地合成 + 门禁
python3 "$ROOT/pipeline/build_srt_from_script.py" --job "$JOB"
python3 "$ROOT/pipeline/compose_video.py" --job "$JOB"
cp -f "$JOB/output/<job_id>.mp4" "$JOB/output/<job_id>.publish.mp4"
python3 "$ROOT/pipeline/qa_before_publish.py" --job "$JOB" --strict

# 发布 / 原址替换（均内置 require_qa_pass）
# ssh 4090-single: pipeline/publish_bilibili.py | replace_bilibili_video.py
```

### 发片门禁（硬规则）

- **未过 QA，禁止 publish / replace**（代码层 `qa_agents.require_qa_pass`，报告必须是 `multi-agent-qa/v2`）。
- 自动角色：`script`（禁 OCR/公式直读/套话）/ `voice`（禁主持腔）/ `audio` / `visual` / `sync` / `gatekeeper`。
- 发片前先整库巡检：`python3 pipeline/qa_fleet.py --jobs "$ROOT/jobs" --strict`。FAIL 的 job 先改讲稿或换音色，再 TTS。
- 完整审片按[审查协议](references/qa-protocol.md)组织独立审稿和复听，沿用工程的 ScriptReviewer、VoiceReviewer、AudioReviewer、VisualReviewer、SyncReviewer 与 ReleaseGatekeeper。无独立审稿条件时如实标自检或未验。工程自动角色不等于独立读者。

### 成片约束（本实验室）

- 画面：1920×1080，逐页硬切，无花哨转场
- 中文旁白用正常语速，大约每秒四个字以上，速度倍率 1.0。处理削峰和句首杂音。论文口播可念一作、已核实的通讯作者和“等人”。共同一作一并保留，通讯身份不按署名次序猜测。
- 音色：同一集从头到尾用同一条合成的标准普通话成年男声（VoiceDesign 参考，不苍老、不方言）。不用 Uncle_Fu，不用北京话 Dylan、四川话 Eric，不用英语男声 Ryan、Aiden，不用采过的真人 ICL，也不用女声。
- 字幕：**中文软字幕**（SRT）；画面不烙字（与部分上游 skill 的 burn-in 不同）
- 简介保留报告、讲者和来源。第一人称改编按实际素材说明来源和 AI 合成配音。仅有论文时说明由讲解者据论文编写，不把自写稿说成原作者的报告，也不暗示有原课件。

## 从公开 Agent Skill 吸收的做法

完整对照：`references/upstream-map.md`。落地到本仓库的要点：

1. **分阶段状态机**（paper-to-bilibili）：slides → narrations → video → upload_ready；缺件 fail-closed。
2. **页数对齐检查**（video-production）：`len(script.pages) == 页图数 == 有效音频数`。
3. **发片前强制听/看**（video-production lessons）：抽帧目视 + 听句首；封面算成片一部分。
4. **硬切 master + 字幕后挂**（ppt-to-explainer-video-ffmpeg）：我们用软字幕等价「字幕变更不重录」。
5. **TTS 友好讲稿**（video-production）：数字/缩写改口述友好写法；破音字规避。
6. **子代理必读 skill**：派任务时写明「先读 `ppt-lecture-video/SKILL.md`」。

**不照搬**：edge-tts / ElevenLabs 默认、竖版小红书轨、硬字幕烧录、SUSTech Beamer 母版（C 线用 RAC 风格）。

## C 线幻灯（英文 + 精简 RAC）

自制论文 PPT 必须分章。先读[分章原则和真实报告实例](references/presentation-structure.md)。方法型论文默认从 Introduction → Related Work → Method → Experiments → Conclusion 起稿，按贡献、知识前提和讲解深度调整。封面后的 Outline 只列一级章节。分别设计一级章节、二级小节、页面标题和页内动画。正式报告译配保留原讲的结构。

自写论文讲解时，先确定看完能回答的一个问题，再选短讲或精读。一个结论有一组足够的对照就讲短。需要观众亲自跟算或辨别几种解释时，展开相应的步骤。只差一段方法时可做中等长度。时长按实录口播、原始演示和必要停顿核算。用户已确认每篇默认选一种讲法，优先考虑短讲。短讲 4–6 分钟、常规讲解 7–10 分钟、深度精读 12–18 分钟，均为起稿参考。只有长短版各有独立的问题值得讲，才考虑同时制作。参看[同篇论文如何选长短](../research-video-direction/references/paper-talk-editing.md#从听众的问题估时)。课程按原教学单元组织，译讲保留原报告的进程。

视觉保持精简 RAC，用户已确认这个风格满足需求。内容和呈现另走流程，出图前必须做完。

1. 流程：`references/paper-ppt-process.md`（先抽证据。主流程图留足空间，表、定性结果与消融按各自需要的阅读尺度排页）
2. 风格母版：`refs/顶会科研汇报 Slides/08_RAC_Animatable-Categories_CVPR2023.pdf`；细则 `references/rac-style.md`
3. 大纲写在 `jobs/<id>/outline.json`。列全论文已有的流程图、定量表、定性和消融，缺项禁止出图、禁止 TTS。区分本片展开、备查和原文缺失，证据清单不规定讲述顺序。
4. 生成页图后再做视觉 QA：`qa_style: rac`（白底、无深色顶栏、无黑底白字底栏、无虚线总结框）

## 检查清单

制作中停两次，发片前再停一次。`publish` / `replace` 会拒绝没有 `output/qa_production.json` 的成片。

```
出图前（C 线论文 PPT，见 references/paper-ppt-process.md）
□ 已核对同题官方视频及内容。只有演示时另做一条论文讲解，明确演示能支持的判断。
□ 自制 PPT 的 Outline 与实际一级章名、顺序一致。换章在画面和口播中都能辨认。章内小节、页面标题和分步动画层次清楚，同一推导跨页讲述连贯。
□ 论文首页完整列出题名、按原顺序排列的全部作者、所属单位和出处。核实共同一作、通讯标记与多单位上标。视触觉系列可采用左上题名配原论文主图的构图，和正文并排检查字体、背景与信息量。
□ 能用证据回答本片问题。需要的前提先交代，再按材料安排方法、结果、反例和限制。检查相关工作、损失、训练、数据集与指标有没有影响判断的遗漏。
□ 证据表：流程图/机制图、定量表、定性（含项目主页视频）、消融，各有出处；没有的写明，不编造
□ 标题点明当前对象、问题或有依据的结论。补充理解所需的信息，不复述标题和图注。
□ 表是原文截图加表注，不重绘；项目页 mp4 写入 manifest page_media

制作前
□ 自写稿已按章通读。首次复述、文风取舍与原件核对相互独立，误读处已经复验。批量检查相邻开场、关键转折和收尾。
□ qa_stage.py --stage pre_tts
□ 抽读 3 页讲稿，对照该页幻灯：能指出这页要看的变化或要算的一步，避免照读 OCR 和套话

做了前几页之后
□ qa_stage.py --stage spot
□ 只听音频能辨清主语、比较条件和否定。带图复听能找到正在讲的对象。缺证据先改稿，口播失真再按原因重录。
□ 听这几页句首。时长失控、逐字符念公式、音色不像讲课 → 停掉重做，不要继续后面的页

发片前
□ 独立审片意见与处置均对应当前版本，修订段落及前后衔接已复查。实际未验项不写作通过。
□ qa_stage.py --stage sample（第 1 页、中间页、最后一页）
□ 看这三帧；听这三段
□ qa_before_publish.py --strict → ok
□ cover.jpg 是当前第一页，不是旧封面
□ 原位替换后等公开 CID 更新，给新 CID 挂中文软字幕。确认 zh 的 is_pub 为 true，再读回字幕条数、文字和时间。核对原 BV、封面、合集和可见性。
```

## 相关本地 skill

- `paper-to-slides`：论文 → Marp/PPT（不做 TTS/发片）
- `video-en-to-zh`：英文演讲视频中文化（另一条线）
- `group-meeting-poster` / `nature-paper2ppt`：组会/论文 PPT，不接本流水线 unless 用户明确要求成片
