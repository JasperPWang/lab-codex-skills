# 验收与自动修复契约

实现位于 `/home/wangpu/projects/VideoEng2Ch/workflow/template/` 和 `scripts/`。新视频只复制代码与中性配置，不复制历史视频数据。排障时按以下证据判断，不另写一套会话内翻译规则。

## 文本与数字

- Whisper 主 ASR、无原文提示的 Qwen3-ASR 提供原声证据；官方人工英文字幕优先交付，自动字幕仅作为辅助证据。
- 本地模型从当前视频及相邻英中句建立语境、术语含义和指代；禁止把某次演讲的人名修补、时间点替换、术语表用于下一场。
- Qwen3 翻译/独立复核，Gemma 4 审查；只接受有证据的最小修改。保留数字、量级、否定、条件、模态、比较和因果。模糊项保留并入 review queue；双方一致不等于音频真值。
- 变更预算锚定最初译稿，不随每次修订重置；保存拒绝记录和 post-audit locks。变动仅失效相关语音缓存及输出。
- 数字提取异常先用原音频复识别和两模型核验。引用必须逐字属于无提示音频证据，不能偷换成字幕/主转写。若只引用错误，可有界重试一次并限制为现有音频文本选项；引用仍不匹配或语义否定均不放行。正确的共享量级、分数、口语年份不强改译文。

## 语义断句与合成前对齐

用户明确要求句子优先。旧组装逻辑以23秒、停顿1.5秒等条件切段，并把短于9秒的完整句子继续合并；这会把“... We / maximize ...”等拆开，分别翻译合成后在句中等待下一时间锚点。

- 新入口 `semantic_segmentation.py` 使用生产双模型：Qwen3按本视频上下文提出连续原文单元，Gemma 4 检查相邻单元。返回文字仅用于定位边界，实际转写始终从原始 ASR 词列表重建；不能把模型改写当成原文。Python核验无漏词、重复、改序、词内切分或跨说话人混合，时间戳保持来源。
- 完整句子优先；长句仅可在完整、自然的分句边界分开。时长、ASR块和上下文窗口都不能直接成为断点。窗口尾部保留上下文，找不到自然断点时扩展窗口；仍失败就阻断，不退回固定秒数分段。
- 复核只做最小边界调整：末尾悬空的 and/so 等可移到下句开头；主谓、动宾、修饰语与名词、条件与结果、附属举例被拆开时合并。完整独立分句之间的连接词不构成无限合并整段的理由。模型失败/改字时有界重试，缓存绑定本视频词序列、模型、语境和时间轴，不套用其他视频的句法结果。
- 2026-11-22 波士顿动力报告暴露了重复口语的复制故障：模型在四次提案中都将 `It's It's` 去掉一个，整流程重启仍复现。文本复制连续失败后，由同一个本地模型只返回原始词的绝对编号作为句末边界，程序从不可变词表重建原文；逐词覆盖、顺序、说话人及 Gemma 独立语义边界审查照常执行。不能删除重复词来绕过检查，也不能从固定时长生成兜底断点。编号提案最多3次，失败仍阻断，证据存 `sentence_boundary_cache/*.indices-v1.attempt*.json`。
- 翻译同时获得相邻原文及本句源时间，只翻译当前完整单元。时间预算是软约束，不允许为了配音赶时间漏译数字、条件或论点；仍经过既有双模型保真和数字验收。
- 每次 `synthesize` 先验证 `sentence_boundaries.json`，生成 `pre_synthesis_plan.json`，记录整句文本哈希、原文词区间、首尾时间、首音偏移范围、最晚结束时间及速度上限。不能在此阶段声称已知真实合成时长。合成后依实际波形在这些源锚点附近排程，保持不截字、不重叠、不累计漂移。
- `sentence_pause_audit.py` 检查每个完整配音单元内部新增长静音，排除首尾padding，容许原声已有犹豫；当前声学门槛为 `max(2秒, 本句原文最大词间空档+0.8秒)`。超过门槛先读取独立ASR的词时间戳，将静音两端实际说出的词映射到已审核中文标点；完整语义边界上的长停顿允许保留。没有词时间戳时补做ASR，不能只按秒数定为错误。确在错误词间断开才同文、同源声纹整句重生成，最多两轮；不得剪除句中内容来通过。该检测不等同于逐句人工试听，句间原有停顿也不应全部抹平。
- `validation.json` 绑定当前 `segments.json`、`sentence_boundaries.json`、`pre_synthesis_plan.json`、`sentence_pause_audit.json` 的哈希。保留全部杂音、独立ASR、保真、数字、响度、公开音频与四字幕轨门槛。验收不通过就阻止上传；不能只改policy字段复用旧音频验收。

用户明确要求修复旧断句时，用以下迁移入口隔离旧索引缓存，然后从原URL入口继续。常规新视频自动使用新配方，不需迁移命令：

```bash
/home/wangpu/projects/VideoEng2Ch/.tools-venv/bin/python /home/wangpu/projects/VideoEng2Ch/scripts/migrate_sentence_revision.py --job /home/wangpu/projects/VideoEng2Ch/jobs/JOB_ID
```

迁移前必须停止该任务的worker；入口会检查进程与锁。旧转写分段、译文、TTS和验收整体归档，复用完整源音频、词级ASR及说话人结果，不复用旧segment_id的校准/TTS缓存。状态在 `segmentation_revision.json`，上传闸门在 `publication_hold.json`；新断句与音频全部验收后才自动释放。已投稿任务保留原BV、标题、英文P2及分P顺序，重建中文P1和相应字幕，通过原地替换入口上传；新CID、两个分P四轨字幕及公开实际音量全部验证后才完成。会议分段任务仍沿用其 `--talk-manifest`，批量修复后可用批量入口 `--resume-failed` 恢复 `segmentation_repair_pending` 任务。

## 配音音质与背景音乐

配音音质验收是通用门槛，不因单次个案而省略：

- 检查每段句首是否有重复噪声/参考尾音重放、音量是否足够、是否被背景音乐干扰。
- **源音混有背景音乐时**：做人声识别与清晰度检查。确认讲者人声可与伴奏区分、ASR/对齐可用、听感清晰；必要时保留人声与伴奏分离证据（如 narration / accompaniment 波形）再进入配音。人声被音乐淹没、分离失败或独立 ASR 无法支持目标读法时阻断并留档，不得用整体响度或波形相关性冒充已听清。
- 发现问题走既有修复入口后复验：句首杂音用 onset 修复；音量用 loudness 修复；同源声纹有界重生成。修复后仍须通过杂音、响度、对齐首音与公开音轨门槛。
- 单片特别糊、某次 CDN/上传失败等只记在对应任务日志或 evaluations，不写成新的全局规则。

## 句首杂音与语音恢复

- 默认使用原讲者的 `speaker_embedding_only` 和 streaming 解码。完整 ICL 参考音频续写会在不同中文句首重放参考尾音；仅调整拼接/淡入、独立 codec 解码或给参考补静音不能稳定消除。保留同源声纹，不改字幕或回退预置声音。实测与消融证据在项目 `evaluations/onset-root-cause-20261020/`；这是专用TTS提示方式变更，不增加通用LLM。
- TTS缓存包含实际参考WAV内容哈希、模型、规范化合成输入和提示/解码版本；不能只依赖参考文件路径，也不能复用旧ICL缓存。原始波形留档，修复音频写入独立版本目录。
- 按说话人比较不同开头语句的前部波形，使用允许时间/相位偏移的多模板匹配。固定 sample-zero 的相关性会漏掉本次 Chelsea 的重复短音。
- 低音量短音同样检查：旧 `.01` RMS门槛漏掉 LeCun/Xing 的声音。现有 v3 检查低至 `.0003` RMS并搜索前300ms中的有效模板；低于门槛不能被描述成已经逐句试听确认无噪音。真实故障/修复对照和延迟、低电平、连续首音测试由 `scripts/tts_onset_regression.py` 执行。
- 只在实际语音前有可靠静音区时切除；保存 raw TTS、每段 cut 和 WAV 哈希。历史切点仅对相同 raw 哈希复用；不得强剪首字。
- 不足三个不同开头的声音生成独立诊断语句，只存 `audio/prefix_probes/`，绝不加入视频或字幕。
- 疑似噪音无安全切点：同源 speaker embedding / 另一解码模式有界重生成，仍无安全结果就阻止发布。
- 小于3秒的干净参考优先使用同源 speaker embedding，禁用预置声音回退。失败不删原转写词，不把孤立词静音来过关。
- token 上限、空值、非有限值、异常超长波形均拒绝；保留同批成功段，只重试失败段。记录实际 decoder/prompt 模式并纳入缓存标识。省略号等仅做合成输入标点归一化，断言所有词和数字原样保留，字幕不改。
- 合成后再检查 aligned WAV 的共同句首及独立 ASR。首音变化先看第二 ASR 对 raw/aligned 的无提示识别；只有两个 WAV 哈希、译文均吻合且两次首音都正确时消歧，否则有界重生成。
- 低置信度短句也走 `verify_aligned_prefix.py --include-review-needed`，不只检查长度超过阈值的整句。短词、人名以无提示的第二ASR及发音核对消歧；如“你”被Whisper误识别成“嗯”、同音姓名字不同，不因此改字幕。只有绑定当前 raw/aligned 哈希及目标文本的证据可用；两个识别器均不支持目标读法才阻断并同文重生成，不删掉孤立词。
- 发音核对保留多音字候选读法；含英文姓名的目标不能用删掉Latin字符后的中文拼音串判错，留作歧义证据。若 raw 主ASR已支持首音，aligned 独立ASR也支持首音，不因第二ASR对raw的另一种同音猜字反复重生成。`test_speech_phonetics.py` 检查多音人名、同音写法及真实缺词反例。
- 2026-11-18起新制作及断句修订固定自然速度1.0；历史1.2上限不是当前默认。视频速度不变、语音不截断、无累计漂移。`speech_timing.py` 围绕每句原始时间锚点前后最多2.2秒排程，同时利用前后空档；原来只允许往前放会误报某些可行的完整句。用绝对边界控制每句偏移，检查重叠、覆盖、末尾和空白段；4项排程回归见 `test_speech_timing.py`。仅修复音频时不改已验收译文，必要时同文有界重生成并保留更合适的候选。

关键证据：`tts_prefix_audit.json`、`tts_prefix_trim_history.json`、`aligned_onset_shift_audit.json`、`tts_generation_recovery.json`、`speech_check_summary.json`、`aligned_speech_check_summary.json`、`aligned_prefix_second_asr.json`、`numeric_audit.json`、`validation.json`。

已发视频出现同类故障时，先确认最新稿件和公开CID，检查 raw / aligned / 本地成片 / 公开音频之间的来源关系。修复入口自动备份并同步任务的 `full_pipeline.py` 和TTS控制项到中性配方，使用普通后台 Python 修复，不重跑翻译：

```bash
/home/wangpu/projects/VideoEng2Ch/pyvideotrans/.venv/bin/python /home/wangpu/projects/VideoEng2Ch/scripts/repair_tts_onsets.py --job /home/wangpu/projects/VideoEng2Ch/jobs/SOURCE_ID --submit
```

`--submit` 仅用于已有授权的原BV修订；省略则只生成/验收本地修复。状态 `output/full/onset_repair_state.json`，要求原译文/转写/源时间戳及英文P2哈希不变、完整音频重验收、新CID与四字幕轨核验。真实平台音频与本地P1抽样波形核对见 `public_audio_verification.json`；不能把只核对CID/字幕说成已经核对公开音轨。

## 音量过低、说话人音量失衡

先比较 raw/aligned WAV、本地P1、当前公开CID音频的绝对响度、峰值和声道。归一化波形相关性对增益不敏感，即使音量低40dB仍可能接近1，不能用它单独验收。`BV1hDnJ6aEoq` 的旧公开中文音轨约−40.5 LUFS；合成器输出随说话人显著变化，旧混音仅衰减过高峰值，不提升过低音量。未发现声道抵消或上传错版。

- `audio_loudness.py` 对每条已验收 aligned 语音做BS.1770响度测量，项目单声道目标−18 LUFS（非B站强制标准），4倍过采样前瞻限幅器控制−2dBTP峰值。孤立峰值不能把整场语音压低；增益恢复有界，异常静音/无穷值/所需增益过大直接阻断。
- 原 aligned WAV及其ASR证据保持不变，响度副本在 `audio/speech_lufs_v1/`。样本数、文本、源时间及配音排程严格不变；不剪字、不插入诊断句。提升后的真实交付片段再做共同句首检测，避免把原来微弱的杂音放大后直接上传。
- `audio_loudness.json` 绑定所有输入/输出WAV、时间轴、完整母带及成片哈希。逐段响度、完整母带与实际AAC默认音轨的响度/真峰值均有门槛，不能只看峰值或给旧验收记录改哈希。
- `verify_public_audio.py` 新增整体绝对响度、真峰值、抽样RMS及相对本地增益检查，同时保留相关性。缓存需先与当前CDN新读的两个字节区间一致；当前公开CID和四字幕轨仍单独核验。`test_audio_loudness.py`、`test_public_audio_levels.py` 覆盖高峰值低语音、不同说话人、时间不变、静音异常以及相关性为1的低音量反例。

已发视频只修音量的持久入口（普通脚本，无通用LLM调用）：

```bash
python3 /home/wangpu/projects/VideoEng2Ch/scripts/repair_audio_loudness.py --job /home/wangpu/projects/VideoEng2Ch/jobs/SOURCE_ID --submit
```

`--submit` 使用已有投稿/修订授权。状态为 `output/full/loudness_repair_state.json`；中断后同命令或原URL通用入口续接，不重译/重新合成。旧替换记录只有在当前公开CID确认是已完成上一修订、英文P2保持不变后才归档至 `loudness_revisions/`，再提交下一次原BV修订；未知或并行改稿不能盲目覆盖。完成必须有新公开P1、英文P2不变、四轨字幕及公开实际响度验收。

## 投稿与字幕

- `publish_result.json` 是已有 BV 的依据；重试只能续这个 BV。网络失败复用分块/完整分P缓存；优先当前官方广告中的可用 CDN，并使用该 CDN 对应的新签名。
- 代理TLS连续失败时刷新项目路由，不重传已完成的分P。`bilibili_network.py` 的IP缓存有效期24小时且绑定当前代理；先验证代理原生DNS通路，失败才试HTTPS DNS及保留SNI/证书校验的IP定向。旧条件曾令过期IP永久复用，出现原生域名正常、定向IP握手失败的情况。不要因此修改共享代理或关闭TLS校验。
- PRE_SUBMIT 写 `publication_attempt.json`；提交结果未知时先核对创作中心，不能盲重发。已发布音频修复保留原 BV/标题/分P顺序及英文P2，等待新的 P1 CID 公共可见后再补字幕。
- 投稿成功不代表字幕成功。两个分P都需 EN/ZH 两轨，共四轨。平台处理中的等待、90秒重试由 Python worker 完成，不用 Codex 轮询。
- 同一CID已有语言仍要先读正文/时间轴；旧内容不能直接记 `already_present`。存在差异时保留已有字幕ID，用紧凑Unicode BCC的 `draft/save` 更新，已知79014拒绝才回退SRT侧载；提交结果按目标SRT哈希及协议版本等待可见，避免重复创建。之前已核验CID的字幕元数据暂空先重试读取，不凭空判断为字幕消失。
- WBI播放器接口有时完全省略 `subtitle` 字段，但同CID的 `/x/player/v2` 仍返回完整字幕。共用的只读 `read_subtitle_metadata` 会回退并严格核对BV/CID；两者仍未知时等待，禁止把None当空语言列表重新创建轨道。独立公开核验也使用此读取及有界重试；缺轨、重名轨和正文差异仍阻断。
- 超长 SRT cue 只拆分，不删字、不截断。读取远端实际字幕正文、条数、时间轴（误差≤350ms），核对本地 SRT 哈希及当前 CID；语言列表或旧 CID 记录不够。
- `verify_video_publication.py` 为只读复核，不上传、不改稿。输出 `public_verification.json`。只有当前媒体校验、非空交付包、正确 BV/CID 和四轨内容全部通过才标 complete。

## 本地交付

先验源音轨完整性，再做ASR。网络中断可能留下完整画面、短音轨，而且FFmpeg退出码仍为0。`source_media_integrity.py` 比较视频和音轨真实起止，不能只看容器时长；转写入口同时核对解码后的WAV实际样本时长。截短源上的译稿、TTS及旧 validation 全部失效，必须隔离后重做，不能靠静音补齐时长。会议源的断点续传音轨恢复见 [conference-reports.md](conference-reports.md)。

`bilibili_package/` 至少包括两个视频、原英文音频、中文音频、英中 SRT，字幕不烙字。Opus 等不能直接复制到 M4A 时另保留原始编码音频，并提供 AAC M4A 兼容副本；转换写入 manifest，不声称 AAC 是字节相同的原件。媒体已有效但打包中断时只恢复打包。manifest 不对自己记哈希，最终包含发布及字幕结果。

自动检查不冒充逐句人工试听；歧义队列可保守留档，不能通过瞎改消灭。真实凭据过期、未知投稿结果、持续验收失败须报告明确原因和续接入口。


## 已发布视频断句复查

2026-11-18用户明确：不通过调整语速解决；中文比英文短所留下的空白可接受，空白必须落在完整意思/合理语义边界。既要检查音频配音单元，也要在合成前优化中文文本的标点断句。不得把“长于某秒数”直接当作旧片缺陷。

项目普通后台入口：

```bash
.tools-venv/bin/python scripts/published_sentence_audit.py --start
.tools-venv/bin/python scripts/published_sentence_repair_queue.py --start
```

工作目录为项目根目录。审查只发现本流程当前 `publish_result.json` 记录的投稿，包括最初位于根目录的旧任务，不遍历归档、不修改账户其他稿件。状态在 `evaluations/published-sentence-audit-20261118/state.json` 和 `repair_state.json`；这是持久目录名，续接使用原目录。第一次审查用当前本地英中译文、配音时间轴、生产双模型，保留逐边界判断与争议。停顿时长只是辅助定位。修订前再查询当前公开BV/CID，未知替换或身份冲突阻断。

`chinese_prosody.py` 的最小标点规划由Qwen提出、Gemma独立复核；汉字/英文/数字顺序、小数和技术词保持不变，不做自由润色。仅末尾标点的差异不触发重制。新的 `chinese_prosody.json` 绑定实际TTS文本，校验及交付门槛检验哈希。词汇、数字与意义问题仍由原保真校准处理，不能用“更自然”绕过保真锁。

后台修订队列仅在本地审查确认拆句错误或通过的内部标点改动后调用 `migrate_sentence_revision.py --revision-key sentence_text_natural_v1` 和通用worker。已获验收的词序、分段区间、说话人均未变化时复用旧译文和语音，分区变化才重新翻译；旧输出归档。已按v4断句且只需标点修改的保留原分区。根目录旧任务先安全接入 `jobs/<源ID>`，保留原始存档。全过程保留原BV、英文P2和原画面，换中文P1并核验两P共四条字幕以及公开音轨。

确认后台PID和状态一次即可，不用Codex持续等待。显存不足时共享GPU锁会等待而不抢占其他任务，最长24小时；资源等待写入 `logs/local_gpu_wait.json`，超过时限真实报错。审查完成、修订完成和公开验收完成是不同状态，不能混称全部完成。模型争议保留为待复核；不能为清空队列盲目合并整段。

断句复查返回的引用必须是实际切口两侧的英文原文；提供程序抽出的英文首尾锚点，让本地模型纠正引用语言、标点或串错段的问题，仍逐字核验。双模型意见不同时，只对实际切口作本地复议，保留初始意见和最终分歧；不靠多数票/改阈值清空争议。已迁移的修订继续复用原公开版本的审查快照，不把尚未发布的工作文本混入该基线。

自然语速下的时长修复不能将排程连锁挤压产生的零剩余预算当成每句的目标长度。仅对自身源时间窗确实过长的语句提出精炼口语表达，Gemma对照英文独立核验全部含义和完整断句后才采用；数字与全片保真门槛仍需通过。不得截音、加速或压缩无辜短句来消除排程错误。

时长精简同样受相对 `calibration/segments_before_translation_calibration.json` 的累计40%字符改动上限约束；在采用提案和TTS之前拦截，不等到全片合成后才报错。超限最多让本地模型重提3次，仍超限则保留原文，不提高阈值或重置基线。修复既有超限时，只能从该句已记录的历史版本恢复合规候选，并重走本地保真、TTS、对齐及全片验收。

标点规划若擅自改词，重试信息须包含出错ID、原文与被拒提案；批次重试失败后隔离到单句。单句仍反复改词时，仅在Qwen与Gemma都明确判定原句当前标点保真且停顿自然后保留原句，并保存两份核验及被拒提案。任一模型不通过仍阻断，不能用静默回退忽略实际断句问题。此流程只使用既有两个本地通用模型。
