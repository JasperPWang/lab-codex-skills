---
name: video-en-to-zh
description: Process English-speaking YouTube or SlidesLive videos with local models, Chinese dubbing, Bilibili publication, and verified English/Chinese subtitles. Use for processing, resuming, repairing, or auditing videos, including a bare video link under this user's saved VideoEng2Ch defaults. Do not publish links merely cited as research references.
metadata:
  short-description: Local video dubbing, upload, repair and subtitle verification
---

# 本地英转中视频工作流

用户已设定：在此工作流中只给视频链接即处理完整视频、上传 B 站并核验英中字幕；明确要求仅下载/不上传时遵从该限制。其他文档中作为参考引用的视频链接不构成投稿请求。

项目固定入口：`/home/wangpu/projects/VideoEng2Ch`。以磁盘状态为准，不依赖历史聊天。当前实现支持单个 YouTube / SlidesLive 演讲链接；合集不能擅自选第一场。视频 URL 的播放时间参数不表示截取授权，默认处理完整视频。

## 新会话只执行入口

```bash
python3 /home/wangpu/.codex/skills/video-en-to-zh/scripts/run_video.py 'VIDEO_URL'
```

入口规范化源ID、去跟踪/播放时间参数、创建隔离任务并去重。默认启动普通 Python 后台 worker，自动下载、调用本地模型、修复、验收、上传两个分P、补交四轨字幕并读取远端内容核验。已有完整结果直接返回，不重译/重合成/重复投稿。

- 仅本地处理：同命令加 `--no-publish`。
- 查看计划：加 `--plan`，不下载、不启动、不调用模型、不投稿。
- 查询进展：加 `--status`，只读小状态文件。
- 已投稿的只读复核：加 `--verify`，核对公开CID及字幕正文/时间轴，不提交。
- 刷新 A800 清单：`python3 /home/wangpu/.codex/skills/video-en-to-zh/scripts/run_video.py --models`。

用户明确选择整场会议录像中的多篇完整报告时，使用 [conference-reports.md](references/conference-reports.md) 的已核对分段清单和批量入口；不要下载整天后冒充单篇报告，也不要从播放时间参数推断截取授权。画面布局以本次用户验收为准。

启动后检查返回的任务/PID一次即可。不要用 Codex 每分钟轮询、逐段翻译或生成一套临时术语规则。后台 worker 不需要 Codex 持续运行；用户问状态时读 `workflow_state.json`，完成时读 `completion.json`。不声称已配置主动通知，也不把“后台已启动”说成“已完成”。

## 持久状态与完成门槛

- 默认/上传授权及模型配置：项目 `workflow/defaults.json`。
- 新任务代码配方：`workflow/template/`，只含中性配置和代码；不从历史任务复制转写、术语、模型判断、说话人或校准队列。
- 各任务：`jobs/<源ID>/`，包括 `job_status.json`、`config.yaml`、`workflow_state.json`、`logs/workflow.log`、`output/full/`。
- 新任务：`completion.json` 的 `complete=true`，同时有最新 `output/full/public_verification.json` 才能报告自动完成。
- 旧任务可能没有 completion.json：用 `--status` 读取当前媒体/交付/四轨哈希门槛，再 `--verify` 取得公开证据；不要因为缺新格式文件重做旧视频。
- `needs_attention`：读 failed_stage、reason 和 resume_command。常规网络/转码等待由 worker 有界重试。真实凭据过期、未知投稿结果或反复验收失败要明确说明，不能放宽门槛假装完成。

## 输出约定

P1 中文配音，P2 英文原声；每个分P均有独立英文、中文字幕，共四轨。画面不烙字。下载最高可用分辨率；官方人工英文字幕优先，自动字幕不冒充官方人工字幕。包中保存两个视频、原英文音频、中文音频、英中 SRT；必要时另外保留原音频编码，M4A兼容副本注明转换。

SlidesLive 必须获取独立的高画质 slide、时序和嵌入视频，再与讲者合成并逐页验证。默认 slide 保留1920×1080，讲者在左上角独立窄栏，镜头只需360p；仅一张静态标题slide时使用高画质全屏镜头。不把人头流误当整场演讲。

修订已发视频保留原BV、标题、分P顺序及未修改的英文P2，仅替换有问题的中文P1。等待新CID公共可见后补交/验证英中字幕。使用项目 `replace_bilibili_audio.py` / `verify_bilibili_audio_replacement.py`，不得另发修订BV。

## 本地模型与语境校准

常规工作只用本地通用LLM双模型与专用ASR/TTS；标题生成也交给本地模型。当前生产组合为 A800 Qwen3-32B Q8 和 Gemma 4 31B Q8。让模型依据当前视频及邻近英中句自适应术语、语境与指代，只接受证据支持的最小保真修改，歧义保留并留档。

需要检查服务、切换模型或了解新权重时再读 [local-models.md](references/local-models.md)。其中记录Qwen3.5-27B已部署但未通过零误改替换门槛的验收结果，并区分已下载权重、可用API和已获生产批准的模型；不能仅凭新/大或显存占用高自动换生产模型。A800用空闲卡，不固定某卡、抢占其他任务或修改共享服务；禁止 reboot。

云模型回退和自动额度重置关闭。不得在本流程中自动消耗 usage-reset credits。凭据不进入skill、提示、日志正文或交付包。

## 合成前先断句与对齐

完整句子是配音基本单元，时间是对齐约束，禁止按固定秒数截句。用户2026-11-18进一步确认：中英文长度差产生的空白可以保留，问题是空白的位置；不要用调节语速解决，当前新制作/断句修订保持自然语速（max_audio_speed=1.0），优先修复文本断句和整句合成。由现有 Qwen3 提出语义边界、Gemma 4 检查相邻句；程序只移动/合并断点，逐词核对原文顺序、覆盖、说话人和原始时间戳。连接词跟随其引出的句子，不能因连续的 and/so 把整段无限合并。

每次 TTS 前先用 `chinese_prosody.py` 规划中文标点：Qwen提出最小标点调整，Gemma复核原意和自然停顿，程序禁止改动/调换任何词语、数字或技术词。正确完整句后的长空白不构成错误；仅补末尾句号也不触发整片重制。再生成 `pre_synthesis_plan.json`：整句合成、绝对时间锚点、可用时间窗及速度/偏移上限。实际音长需合成后验证，不能用预估时长冒充已对齐。长静音先用独立ASR词时间戳核对是否位于已审核中文标点/语义边界；合理停顿保留，句中错误断点才触发整句有界重生成，禁止剪字或按时长再切句。常规规划、校准与重试均走本地模型/普通脚本，禁止改为 Codex/GPT 逐句处理。修订旧版及证据文件见 [断句修订流程](references/acceptance-and-repair.md#语义断句与合成前对齐)。

历史已发视频的批量语义/中文断句复查与修复入口见 [已发布视频断句复查](references/acceptance-and-repair.md#已发布视频断句复查)。先审查当前文字和音轨记录，仅对有具体语义或标点证据的任务启动原BV修订；停顿秒数只是定位信息。

## 修复与验收

正常运行无需加载细节；排障、升级或修订时读 [acceptance-and-repair.md](references/acceptance-and-repair.md)。既有脚本包含：同源声纹合成以避免参考尾音重放、低电平及时间偏移句首杂音检测、真实录音回归、安全静音切点、诊断语句隔离、同源声音有界重生成、token上限拒绝、对齐首音独立ASR复核、数字证据与严格引用、累计修改预算及锁、代理/CDN断点恢复、非空交付包和四轨字幕内容验收。逐段响度平衡、AAC真峰值和公开音轨绝对音量也必须通过；波形相关性不能证明听得见。音量故障用响度修复入口复用已验收语音，不重译或重合成。

不要绕过验收、不经证据删除首音、硬改歧义译文、因模型意见一致就视作原声真值。自动检查不冒充人工逐句试听。最终给真实链接、完成状态及实质性未决项；用户要求少汇报时保持简洁。
