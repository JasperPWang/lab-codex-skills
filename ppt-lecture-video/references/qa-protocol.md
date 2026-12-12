# 发片前审查协议

## 自动

```bash
python3 pipeline/qa_before_publish.py --job jobs/<id> --strict
```

| Agent | 查什么 |
|---|---|
| audio | 缺轨、失控时长、过静/削波、句首 burst→quiet→speech |
| visual | 缺页、比例；C/`qa_style=rac`：白底、无深色顶栏、无奶油/橙卡片（虚线框可有） |
| sync | MP4 音画轨、时长对齐、中文软字幕覆盖 |
| gatekeeper | 汇总 + 成片新鲜度；publish/replace 调用 `require_qa_pass()` |

## 人工多智能体（建议）

1. AudioReviewer — 听句首/句尾噪声  
2. VisualReviewer — 对照 `references/rac-style.md`  
3. SyncReviewer — 页序与字幕  
4. ReleaseGatekeeper — 三审 + 自动 QA 全过才发片  

详见工程内 `pipeline/QA_MULTI_AGENT.md`。
