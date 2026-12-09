# A800 模型与最少 Codex 用量

资源清单：`/home/wangpu/projects/VideoEng2Ch/workflow/a800_models.json`。刷新命令：

```bash
python3 /home/wangpu/.codex/skills/video-en-to-zh/scripts/run_video.py --models
```

这是只读清点。NFS/SSH 超时保留上次清单，失败写 `logs/a800_inventory_last_failure.json`；不要把读取超时理解为模型丢失。

## 当前生产配置

- 翻译、上下文生成及独立保真复核：`qwen3:32b-q8_0`。
- 独立审校：`gemma4:31b-it-q8_0`。
- 项目专用 Ollama：A800 `127.0.0.1:11435`；本机通过 SSH 隧道访问 `127.0.0.1:11436`。不是共享的11434服务。
- 专用模型：本机 Whisper large-v3、Qwen3-ASR-1.7B、Sherpa diarization、Qwen3-TTS Base。常规任务仅两个通用 LLM，不因资源多就把图像/视频生成模型也塞进翻译流程。

以上组合已经通过本项目双模型 GPU 常驻及干净/错误用例回归。新任务自动 `ensure_reviewer.sh` 检查服务、空闲 GPU、UUID→Vulkan 映射、常驻与回归；可用任一空闲 A800，不固定卡号。

## Qwen3.5-27B 已部署，未纳入视频生产

2026-10-20 已在 A800 完成全 BF16 单卡部署，约53GiB显存、8192 token上下文，全部参数在GPU；5965 token实测保留开头/结尾证据并正确保留否定，未知模型/超限上下文被拒绝。按当前空闲物理GPU的UUID选择设备，不固定卡号。部署和语义验收是独立状态。候选未入选后已释放测试显存，保留完整环境和按需启动入口。

- 本地推理副本及独立venv：A800 `/KONGdehui/wangpu/projects/VideoEng2Ch-qwen35/`；权重 `weights/` 的11片已与固定官方revision的SHA-256逐片核对。原NFS权重仍在 `/group_file/KONGdehui/wangpu/models/llm/Qwen3.5-27B/`。NFS可出现元数据可读但大文件RPC卡住，不能仅凭端口或目录判定恢复；推理使用本地副本。
- 后端：Torch2.6.0+cu124、Transformers5.3.0、FLA0.4.1、XGrammar0.2.8；使用模型完整词表和两个EOS ID，标准严格JSON解析与schema校验。不要恢复不兼容的旧LMFE约束器或靠宽松JSON修补来通过验收。
- 服务仅监听 A800 `127.0.0.1:11437`，SSH转发本机 `127.0.0.1:11438`，模型名 `qwen3.5:27b-bf16`。这是Transformers的Ollama协议适配器，不是原Ollama中新安装的tag；不改共享11434或原项目11435。
- 手动研究/复测时启动并核对物理GPU：`python3 /home/wangpu/projects/VideoEng2Ch/scripts/ensure_qwen35.py`。只使用已部署环境与完整权重，不自动下载、换模型或进入视频流程。停止本项目服务的方法见项目 `deployment/qwen35/README.md`。

同一24条校准回归：原Gemma审校→Qwen3复核接受11/11处已知错误修复、正确译文误改0/13；Qwen3.5审校→Qwen3复核为10/11、误改1/13；Gemma审校→Qwen3.5复核为11/11、误改1/13。因此两种替换方式均未通过原门槛，**生产保留Qwen3-32B Q8 + Gemma 4 31B Q8**，常规视频不额外调用第三个模型。

失败例：复核放行了把未完成英文连接片段补成“而且没有这些”的改动；反向角色还放行了仅让表述更简洁的改写。模型同意仍不足以证明必须修改或补写。不得将这种推测固化为术语或全局规则，也不得仅为更换模型而放宽零误改门槛。

完整翻译/双向匿名盲评、原始调用、角色对比与判定存于项目 `evaluations/qwen35-27b-20261020/`；读 `REPORT.md`、`decision.json` 与 `workflow/model_upgrade.json`，不要从模型名称或已下载推断已获生产批准。比较脚本运行本地模型，普通Python负责等待/重试，不需要Codex逐句参与。

另有Qwen3-VL-8B-Instruct环境、Hugging Face snapshot及多种图像/视频权重；仅在需要画面证据且明确验证服务后使用，不默认加入通用LLM双模型流程。

后续升级仍须先验证权重/环境、项目端口及空闲GPU，再做JSON、语境、数字、否定、源证据、最小补丁、零误改和并发显存回归，达到同一门槛才更新defaults。A800禁止reboot，不抢占别人的任务或修改共享服务。

## 用量边界

新会话只需选择 skill、启动/查询 worker。不要让 Codex 逐段翻译、逐段重写术语规则、每分钟读日志或反复轮询平台。Python 脚本负责编排，本地 LLM 负责语义任务；缓存、状态、回归和重试均落盘。

没有后台 Codex/ChatGPT 定时任务，也不会因等待平台处理而持续调用 LLM。worker 完成时保存 `completion.json` 和 `workflow_state.json`；查询这些小文件即可。没有配置跨应用主动完成通知，不声称启动后台进程等于已完成。

云/API 校准回退默认关闭；不得自动消耗 usage-reset credits。只有当前会话明确“使用一次额度重置”才可兑一次。凭据只从项目受保护路径读取，不放进 skill、模型提示或交付包。

## 推理服务故障续接

`/api/version`正常不能证明模型可用。若实际请求500，先读项目11435日志和空闲GPU：当前卡仍空闲也可以重启本项目服务一次，不需要强制换卡。不得触碰共享11434或其他任务。冷权重读取在磁盘拥堵时可能超过旧5分钟上限；当前启动脚本等待20分钟，首轮双模型smoke等待25分钟，并仍要求两模型完整驻留GPU和回归通过。各阶段保留远程模型2小时，不因本机ASR/TTS主动卸载A800权重。加载超时与显存不足分开诊断，不以服务端口正常替代生成检查。
