---
name: ppt-lecture-video
description: >-
  Academic PPT/PDF → Chinese narrated 1080p lecture video → Bilibili, with multi-agent
  audio/visual/sync QA. Lab stack at /Volumes/MacSSD/Downloads/ppt-lecture-video
  (Qwen3-TTS on 4090, soft SRT, hard-cut). Use for ppt lecture video, slides to Bilibili,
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

| 模式 | 输入 | 幻灯语言/风格 |
|---|---|---|
| **A** `from_course` | 课程 PPT + 讲义 | 保留原页 |
| **B** `from_slides` | 公开 Workshop PDF | 保留原页 |
| **C** `from_paper_ppt` | 论文 → **自建英文 PPT** | **默认仿 `08_RAC_…CVPR2023.pdf`**（白底、Times 黑标题；无黑底白字底栏、无虚线总结框；见 `references/rac-style.md`） |

旁白默认**中文**；C 线画面用**英文**即可。

## 课件里有演示视频时

- 写稿前核对源文件。对 PDF 运行 `python3 scripts/pdf_media.py 源文件.pdf`（需 PyMuPDF），逐页检查 RichMedia、Movie、Screen、文件附件与外链，记录页码、播放区域、源文件和时长。满页白框、小播放键或有 REC 字样的页面都要查原始对象。仅有截图时如实保留，不能捏造运动。
- PDF 内嵌视频按原区域、原比例和原速播放，保留标签和公式。一页多窗要逐窗检查。按实际动作写口播，时长取动画和旁白的较长者，旁白更长时停在末帧。原生 PPTX 仍用 PowerPoint 原动画导出，勿把抽出的视频贴回静态页。
- 发布前解码最终 MP4，在每个播放区域对照源视频首、中、尾和关键动作，检查时序、裁切、白框及冻结。批量处理时在时间轴上逐帧比对区域缩略图，按源视频自身的变化核验。任一演示丢失、错位、时长不足或被静帧替代，都先修复并重验。静态页计数和仅听音频无法确认播放。

## 强制流水线（不可跳步）

```text
intake → pages/script
  → qa_stage.py --stage pre_tts          （讲稿/音色不过，禁止开 TTS）
  → TTS 前几页
  → qa_stage.py --stage spot             （读并听第 1–3 页，不过就停，不要录完全集）
  → TTS 剩余页
  → compose
  → qa_stage.py --stage sample           （首、中、尾页必须有音，且与当前讲稿一致）
  → qa_before_publish --strict
  → 读抽查稿、听抽查音、看抽查帧
  → publish/replace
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
- 人工建议并行：ScriptReviewer、VoiceReviewer、AudioReviewer、VisualReviewer、SyncReviewer → ReleaseGatekeeper。  
  细则：`$ROOT/pipeline/QA_MULTI_AGENT.md` 与本 skill `references/qa-protocol.md`。

### 成片约束（本实验室）

- 画面：1920×1080，逐页硬切，无花哨转场
- 中文旁白用正常语速，大约每秒四个字以上，速度倍率 1.0。处理削峰和句首杂音。论文口播可念一作、已核实的通讯作者和“等人”。共同一作一并保留，通讯身份不按署名次序猜测。
- 音色：同一集从头到尾用同一条合成的标准普通话成年男声（VoiceDesign 参考，不苍老、不方言）。不用 Uncle_Fu，不用北京话 Dylan、四川话 Eric，不用英语男声 Ryan、Aiden，不用采过的真人 ICL，也不用女声。
- 字幕：**中文软字幕**（SRT）；画面不烙字（与部分上游 skill 的 burn-in 不同）
- 简介：只写报告/讲者/来源，不写制作流程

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

视觉保持精简 RAC，用户已确认这个风格满足需求。内容和呈现另走流程，出图前必须做完。

1. 流程：`references/paper-ppt-process.md`（先抽证据，再按结论列页；流程图独占页面；定量表、定性结果、消融各自成页）
2. 风格母版：`refs/顶会科研汇报 Slides/08_RAC_Animatable-Categories_CVPR2023.pdf`；细则 `references/rac-style.md`
3. 大纲写在 `jobs/<id>/outline.json`。缺流程图、定量表、定性或消融（论文里有却没列），禁止出图、禁止 TTS
4. 生成页图后再做视觉 QA：`qa_style: rac`（白底、无深色顶栏、无黑底白字底栏、无虚线总结框）

## 检查清单

制作中停两次，发片前再停一次。`publish` / `replace` 会拒绝没有 `output/qa_production.json` 的成片。

```
出图前（C 线论文 PPT，见 references/paper-ppt-process.md）
□ 论文首页完整列出题名、按原顺序排列的全部作者、所属单位和出处。核实共同一作、通讯标记与多单位上标。视触觉系列可采用左上题名配原论文主图的构图，和正文并排检查字体、背景与信息量。
□ 结构：Goal → Problem（逻辑链+相关工作流程图，可一页多图）→ Method（含损失、训练）→ Result（数据集、指标，再表/定性/消融）
□ 证据表：流程图/机制图、定量表、定性（含项目主页视频）、消融，各有出处；没有的写明，不编造
□ 每页标题是结论；标题下 1–2 句说明性总结（非照抄图注）
□ 表是原文截图加表注，不重绘；项目页 mp4 写入 manifest page_media

制作前
□ qa_stage.py --stage pre_tts
□ 抽读 3 页讲稿，对照该页幻灯：讲的是这一页的结论，不是 OCR，也不是套话

做了前几页之后
□ qa_stage.py --stage spot
□ 听这几页句首。时长失控、念公式、音色不像讲课 → 停掉重做，不要继续后面的页

发片前
□ qa_stage.py --stage sample（第 1 页、中间页、最后一页）
□ 看这三帧；听这三段
□ qa_before_publish.py --strict → ok
□ cover.jpg 是当前第一页，不是旧封面
□ 发出后确认软字幕挂上
```

## 相关本地 skill

- `paper-to-slides`：论文 → Marp/PPT（不做 TTS/发片）
- `video-en-to-zh`：英文演讲视频中文化（另一条线）
- `group-meeting-poster` / `nature-paper2ppt`：组会/论文 PPT，不接本流水线 unless 用户明确要求成片
