---
name: video-en-to-zh
description: Select the official English presentation for a requested paper video. Process English-speaking YouTube or SlidesLive videos with local models, Chinese dubbing, Bilibili publication, and verified English/Chinese subtitles. Use for processing, resuming, repairing, or auditing videos, including a bare video link under this user's saved VideoEng2Ch defaults. Research links and sources found during a search do not authorize publication.
metadata:
  short-description: Local video dubbing, upload, repair and subtitle verification
---

# 本地英转中视频工作流

## 指定论文先查官方视频

用户点名一篇论文要做讲解时，先从项目页、作者或实验室主页、会议日程与官方频道找同题视频，覆盖 YouTube、SlidesLive 和作者自托管的报告。核对题名、作者、版本和发布来源。读转录或听原声，查看方法段和实验段，记录能定位的时间与内容。标题、时长、有字幕或有人说英语都不能单独决定做法。

- **有正式英文讲解**。讲者解释研究问题、核心方法或推导，并用实验、证明或实例交代依据，内容覆盖任务范围，优先英转中。保留原讲者人称、原意、章节、页序和演示时点。含演示的完整报告也走这一条。
- **只有 Demo**。即使作者配了英文旁白，逐个介绍场景、性能或对比效果，仍属于演示。继续查找完整报告。只有演示或预告时，按[论文讲解](../ppt-lecture-video/SKILL.md)独立制作一条有章节的中文视频，依据原论文、补充材料和可用课件组织方法与证据。把可用的官方片段放到它能说明的地方，标出处与条件。区分原作者原话、屏幕文字和自写解释。不得把整段演示译配后当成完整论文讲解交付，也不额外发布一条 Demo。
- **证据不足**。区分未找到、无法访问和内容待核。保留候选链接与依据，不能凭首页缩略图给视频定性。用户明确指定翻译某条原片时，遵从该范围。

完整报告和单独演示都在时，优先选完整报告。遇到短讲或带方法概览的项目片，试着只凭原讲复述关键一步怎样完成、为什么这么做、作者怎样检验。原讲能满足这次的讲解深度，短也可以译配。只报方法名或用几句话概括就切到逐场展示，关键一步仍需回论文补讲，按演示处理。举例见[讲解与演示的复核边界](../ppt-lecture-video/references/presentation-structure.md#复核边界)。

确定译配前回听关键原声，核对图例、论文版本和演示条件。字幕与图页不合时先查上下文，自动转写不足以认定讲者说错。有确证的更正另标编者注。使用原片前核对素材可用范围及署名，区分公开观看与获准再发布。

检索所得、文献引用和研究样本中的链接只作来源。仅在制作已获授权且未暂停时启动对应处理，沿用该任务的发布范围和原稿去重要求。已发同题稿先查原 BV 和分 P，原位替换不得直接走默认新投稿入口。

## 用户直接提交视频链接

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

校听中文译配时用[科研口播文风](../anti-ai-slop/references/speaking.md)中的原讲规则，处理译腔、指代、断句与同步。分清主持人、讲者与提问者，保留各自的人称、问候、判断强度、限定、原顺序和时间约束。原讲重复重点、改变看法或在问答里才交代条件，按原位置保留。禁止套用自写稿的删改办法。

获准复审时按[多智能体审查](../anti-ai-slop/references/talk-review.md)分开记录听者理解、原讲保真与音画同步。只在本地处理和既有权限允许的范围分发。不得把原声或逐句稿交给外部审稿服务，不让 Codex/GPT 逐句改译。保留本地双模型流程与全部验收条件。模型双审不能冒充独立复听。只审稿、查来源或暂停制作时不启动后台任务。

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
