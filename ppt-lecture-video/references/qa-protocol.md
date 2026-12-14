# 发片前审查协议

## 自动

```bash
python3 pipeline/qa_before_publish.py --job jobs/<id> --strict
```

| Agent | 查什么 |
|---|---|
| script | OCR/公式直读、套话、口播 URL、中文占比过低。不过则禁止 TTS 发片 |
| voice | 主持腔/提问环节参考句。不过则换 `voice_bank` 里的讲课音色再录 |
| audio | 缺轨、失控时长、过静/削波、句首 burst→quiet→speech |
| visual | 缺页、比例；C/`qa_style=rac`：白底、无深色顶栏、无奶油/橙卡片（无虚线底栏） |
| sync | MP4 音画轨、时长对齐、中文软字幕覆盖 |
| gatekeeper | 汇总 + 成片新鲜度；`schema` 必须是 `multi-agent-qa/v2` |

整库：`python3 pipeline/qa_fleet.py --jobs jobs --strict` → `jobs/_fleet_qa.json`。

制作过程中的停点（缺一不可发片）：

| 时机 | 命令 | 不过则 |
|---|---|---|
| 开 TTS 之前 | `qa_stage.py --stage pre_tts` | 不加载模型。TTS 脚本自己也会再查一次 |
| 前几页录完 | `qa_stage.py --stage spot` | 停掉队列，改讲稿或音色后再录 |
| 合成之后、上传之前 | `qa_stage.py --stage sample`，再 `qa_before_publish.py --strict` | `require_qa_pass` 拒绝上传 |

`sample` 固定查第 1 页、中间页和最后一页，而且必须对应当前 `script.json`。讲稿改过之后，旧的抽查记录作废。

## 人工多智能体（建议）

1. ScriptReviewer — 讲稿是讲解而不是念幻灯 OCR  
2. VoiceReviewer — 参考句是讲者而不是主持人  
3. AudioReviewer — 听句首/句尾噪声  
4. VisualReviewer — 风格对照 `references/rac-style.md`；内容和呈现对照 `references/paper-ppt-process.md`（结论标题、主图独占、表可读）  
5. SyncReviewer — 页序与字幕  
6. ReleaseGatekeeper — 以上全过 + 自动 QA 才发片  

详见工程内 `pipeline/QA_MULTI_AGENT.md`。
