# 会议录像中的完整报告与批量任务

用户明确要求从会议录像中选取多篇报告时，先用官方论文日程、实际画面和发言核对每篇身份及起止。官方列表可能按字母排序，不能据此推断播放顺序。保留完整报告及对应问答，排除相邻报告。代理讲者须如实注明，不自动称为论文作者。人工英文字幕优先；直播自动字幕仅作边界线索及源复核证据。

单篇仍用通用入口：

```bash
python3 /home/wangpu/.codex/skills/video-en-to-zh/scripts/run_video.py 'SOURCE_URL' --talk-manifest /absolute/report.json
```

清单字段：`source_url`、`start_seconds`、`end_seconds`、`title`、`paper_url`、`boundary_verified:true`、非空 `boundary_evidence`。企业分享等非论文报告使用 `reference_url` 指向官方演讲日程，省略 `paper_url`，不能编造论文归属。证据可含 `files:[{path,sha256}]`，运行时核验文件。每个范围用源ID与起止时间摘要生成独立任务，避免同一天多篇报告相互污染。URL 的 `t=` 不作为截取授权。不要把整天的源标题或全文上下文用于单篇翻译；私有完整元数据存 `.source.metadata.json`，当前报告的元数据存 `.original.info.json`。

批量清单为 `{name,publish:true,reports:[{slug,title,source_url,manifest,job}]}`。启动及查看：

```bash
/home/wangpu/projects/VideoEng2Ch/.tools-venv/bin/python /home/wangpu/projects/VideoEng2Ch/scripts/video_batch.py --manifest /absolute/batch.json --start
/home/wangpu/projects/VideoEng2Ch/.tools-venv/bin/python /home/wangpu/projects/VideoEng2Ch/scripts/video_batch.py --manifest /absolute/batch.json --status
```

批量监督器是普通后台 Python；逐项复用 canonical worker，推理阶段有全局锁，上传等待可以并行。正常重试由 worker 有界处理；不自动重投结果未知的稿件，不放宽语音/翻译验收。若某任务已退出，先读其 `workflow_state.json` 的原因与恢复命令；监督器不会自动消耗额度或掩盖失败。恢复该任务后可再次启动监督器。只有每项 completion 和公开核验均完成，batch_state 才标记 complete。

已查明并修复失败原因后，批量启动命令加 `--resume-failed`，每个失败任务只恢复一次；它不盲目重试 `submitting/unknown` 投稿。仅再次 `--start` 会继续监看，不能把旧失败任务误报为已经重启。

## B 站合集

用户明确要求把已有报告放进合集时，使用 `scripts/bilibili_collection.py --manifest /absolute/collection.json --sync`。清单包含 `title`、`description`、`authorization`、有序 `jobs`；只纳入通过当前媒体验收及四轨公开核验的任务。创建前读现有同名合集并复用，按稿件原 P1 作为合集入口，保留原 BV、中文/英文两个分 P 及字幕；禁止擅自从其他合集移出稿件。创建/添加结果未知时先读回核对，不盲目重复提交。

仍有制作中的报告时，加 `--start` 启动普通 Python 监督器；每5分钟读取结果，最长48小时，无模型调用。完成后自动追加并核验公开成员顺序、合集关联及原分 P CID；不会替代视频本身的验收或上传。`--status` 读取同目录 `collection.state.json`。连续网络/接口失败会停为 `needs_attention`，不得把“已启动”说成“已入合集”。

2026-11-20 用户授权的 CoRL 合集清单：项目 `research/corl2026-20261116/collection.json`。按原六场顺序排列，波士顿动力 Alberto Rodriguez 报告追加为第七场。该企业分享身份/边界证据位于 `research/corl2026-boston-dynamics-20261120/talk.json`；日程标题与实际片头略有不同，保留两个原始标题及来源。

2026-11-16 CoRL 六篇清单：`/home/wangpu/projects/VideoEng2Ch/research/corl2026-20261116/batch.json`，用户已验收最初官方画面布局，随后明确拒绝放大重排版本。不要应用同目录 `preview-layout.json` 中已被拒绝的裁剪方案。最高可用分辨率下载，精确报告边界需要一次高质量编码；后续配音封装保持画面流，避免再次损失。放大裁剪不增加原始细节。

用户反馈 slide 模糊时，区分整幅分辨率与 slide 实际像素。先核对下载时所选格式和当前最高格式，再从已上传分P的真实1080P流与本地源提取相同时刻、同一页的帧，检查小字区域；不能只凭整片码率或播放器的1080P标签推断清晰度。SSIM仅用于定位额外转码损失，不能证明文字可读。优先查对应演讲的官方独立slide/PDF，核对页序、动画和嵌入视频；论文图或另一场报告的PPT不能直接替代。已有布局授权继续有效，不把放大到4K说成恢复原生细节。

DreamZero 2026-11-19诊断：下载已使用最高1080P Premium（616），官方合成中的slide约1306×736；4:00与5:50两帧的公开标准1080P slide区域与本地源SSIM约0.999/0.996，小字在源中已偏软。官网/作者/项目页暂未找到对应原始PPT，OpenReview附件未能核实。证据为项目 `evaluations/published-sentence-audit-20261118/dreamzero-visual-quality-review.json`。此状态是“源清晰度受限”，不是“画质修复完成”；不阻塞独立通过验收的断句修订，也不能为此擅自恢复被拒绝的裁剪布局。已准备好的媒体恢复上传无需等待其他任务的模型锁，仍执行源一致性、媒体、替换CID及四轨字幕门槛。

YouTube 下载统一经 `scripts/youtube_dlp.py`。遇到代理 DNS 导致 TLS/EOF 失败，项目的 `youtube_network_proxy.py` 使用本机 CONNECT 中继和 HTTPS DNS 更新 Google 目标地址，保留原域名/SNI及证书验证；不改共享代理或关闭 TLS。源下载日志与完整媒体元数据含签名 URL，应保护权限且不整段输出。

2026-11-18 修复：远程 WebM 音频在代理连接中断后只剩61–79秒，FFmpeg仍成功输出完整591–685秒画面。不能只验容器时长。`source_media_integrity.py` 在源下载后检查真实音轨起止，`full_prepare_asr.py` 同时要求提取WAV的实际时长吻合；最终验证重复检查。报告下载发现截短时，使用 `cache/conference-audio/` 的完整AAC原音轨（HTTP分块、断点续传与有界重试）精准截取并复制封装，画面包哈希保持不变。已有源哈希或转写时必须先隔离未发布的旧修订及所有派生缓存，不能替换音轨后复用旧译稿/TTS或放宽打包门槛。已有投稿先核对，不使用未发布任务的恢复方法。此次六场恢复证据位于 `evaluations/conference-audio-recovery-20261118/acceptance.json`；这份源恢复证据本身不代表上传完成。
