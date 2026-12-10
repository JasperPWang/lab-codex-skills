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

## 可复用制作与验收要求

以下为跨视频通用门槛。个案（某片特别模糊、某次上传失败、某会议布局例外等）只记在对应 `jobs/<源ID>/` 或 evaluations，不升格为通用规则。

1. **语义断句与对齐**：以完整句子为配音单元，按语义边界切分并对齐时间轴；禁止按固定秒数截句。中英文长度差产生的自然留白可保留，空白须落在合理语义边界；不以加快语速填满时间（新制作/断句修订 `max_audio_speed=1.0`）。Qwen3 提边界、Gemma 4 复核相邻句；程序只移动/合并断点，逐词核对原文顺序、覆盖、说话人与时间戳。
2. **配音音质**：检查每段句首是否有重复噪声/参考尾音、音量是否足够、是否有音乐干扰。源音混有背景音乐时，须做人声识别与清晰度检查：确认讲者人声可分离、可听清，再用于 ASR/对齐/配音参考；人声被音乐淹没或无法可靠识别时阻断并留证据，不得假装已听清。问题按已有 onset / loudness / 同源声纹重生成等修复入口处理并复验；波形相关性不能单独证明听得见。
3. **画面质量**：下载最高可用分辨率。SlidesLive 须取独立高画质 slide、时序与嵌入视频再合成；默认 slide 保留 1920×1080 且占比足够大，讲者镜头在左上角独立窄栏（约 360p）；仅静态标题 slide 时可用高画质全屏镜头。不把人头流误当整场；不因单片源糊而改写通用布局规则。
4. **字幕与上传验收**：官方人工英文字幕优先，自动字幕不作官方冒充；字幕保持独立文件，画面不烙字。P1 中文配音、P2 英文原声，各带 EN/ZH 共四轨。上传后核验两个分 P 的公开 CID 与四轨字幕正文/时间轴；完成须 `completion.json` 的 `complete=true` 且有最新 `public_verification.json`。
5. **本地模型与保真审校**：只用本地通用 LLM 双模型与专用 ASR/TTS；当前生产为 A800 Qwen3-32B Q8 + Gemma 4 31B Q8。结合当前视频及邻近英中句审校，只接受有证据支持的必要最小修正，保留原意，避免过度改写；歧义留档。禁止改为 Codex/GPT 逐句处理；云回退与自动额度重置关闭。
6. **自动化入口与完成门槛**：只给视频链接即走完整流程（下载→本地模型→修复→验收→双分 P 上传→四轨字幕核验）。已有完整结果直接返回，不重译/重合成/重复投稿。音视频交付、字幕与公开投稿核验全部通过才算完成；`needs_attention` 须报告真实原因与 `resume_command`，不能放宽门槛假装完成。

包中保存两个视频、原英文音频、中文音频、英中 SRT；必要时另留原音频编码与 AAC M4A 兼容副本并注明转换。修订已发视频保留原 BV、标题、分 P 顺序及未改英文 P2，仅换有问题的中文 P1；用 `replace_bilibili_audio.py` / `verify_bilibili_audio_replacement.py`，不得另发修订 BV。

## 本地模型运维

需要检查服务、切换模型或了解新权重时再读 [local-models.md](references/local-models.md)。其中记录 Qwen3.5-27B 已部署但未通过零误改替换门槛；不能仅凭新/大或显存占用高自动换生产模型。A800 用空闲卡，不固定某卡、抢占其他任务或修改共享服务；禁止 reboot。凭据不进入 skill、提示、日志正文或交付包。

## 断句与合成细则

每次 TTS 前用 `chinese_prosody.py` 规划中文标点：Qwen 提最小标点调整，Gemma 复核原意与自然停顿；程序禁止改动/调换词语、数字或技术词。正确完整句后的长空白不构成错误。再生成 `pre_synthesis_plan.json`（整句合成、绝对时间锚点、可用时间窗及偏移上限）；实际音长须合成后验证。长静音先用独立 ASR 词时间戳核对是否位于已审语义边界；句中错误断点才整句有界重生成。修订入口见 [断句修订流程](references/acceptance-and-repair.md#语义断句与合成前对齐)；已发片批量复查见 [已发布视频断句复查](references/acceptance-and-repair.md#已发布视频断句复查)。

## 修复与验收细则

正常运行无需加载细节；排障、升级或修订时读 [acceptance-and-repair.md](references/acceptance-and-repair.md)。既有脚本覆盖：同源声纹合成、句首杂音、响度、数字保真、代理/CDN 断点恢复、四轨字幕内容验收、公开音轨绝对音量等。有背景音乐时的人声识别与清晰度检查见该文档 [配音音质与背景音乐](references/acceptance-and-repair.md#配音音质与背景音乐)。

不要绕过验收、不经证据删除首音、硬改歧义译文、因模型意见一致就视作原声真值。自动检查不冒充人工逐句试听。最终给真实链接、完成状态及实质性未决项；用户要求少汇报时保持简洁。
