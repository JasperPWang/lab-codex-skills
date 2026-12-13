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

## 强制流水线（不可跳步）

```text
intake → pages/script → TTS(Qwen3 ICL@4090) → compose(硬切1080p)
  → qa_before_publish --strict（多智能体）→ publish/replace → 挂软字幕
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
- 旁白：中文；`tts_speed=0.96`；削峰 + **句首 glitch 切除**
- 音色：`voice_bank/` 克隆，避免固定预设音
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

## C 线幻灯（英文 + RAC）

1. 风格母版：`refs/顶会科研汇报 Slides/08_RAC_Animatable-Categories_CVPR2023.pdf`
2. 生成页图：`python3 $ROOT/pipeline/build_c_slides_rac.py --job $ROOT/jobs/C_neural-vsf`
3. Visual QA：`qa_style: rac`（白底、无深色顶栏、无黑底白字底栏、无虚线总结框）

## 检查清单（每次发片前）

```
□ qa_fleet.py：该 job 的 script_ok 且 voice_ok（否则先改稿/换音色，不要开 TTS）
□ script 页数 == pages/*.png == audio/*.wav
□ 抽 3 页讲稿：中文讲解，无「这一页讲 / 细节对照讲义 / 公式乱码」
□ voice.json 参考句是讲课，不是提问/串场
□ 抽 3 页目视（风格/乱码/裁切）
□ 听 3 段句首（无 burst→静音→正片）
□ qa_before_publish.py --strict → ok（schema v2）
□ cover.jpg 存在且非灰图
□ publish/replace 成功后确认软字幕挂上
```

## 相关本地 skill

- `paper-to-slides`：论文 → Marp/PPT（不做 TTS/发片）
- `video-en-to-zh`：英文演讲视频中文化（另一条线）
- `group-meeting-poster` / `nature-paper2ppt`：组会/论文 PPT，不接本流水线 unless 用户明确要求成片
