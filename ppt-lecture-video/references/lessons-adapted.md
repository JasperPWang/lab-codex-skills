# 改编自 video-production-skill 的教训（实验室版）

1. **路径以 job 为准**：TTS/合成读写 `jobs/<id>/`，勿写死脚本目录产物。  
2. **页数三对齐**：script / PNG / WAV 数量必须一致。  
3. **目视抽帧**：合成后 `ffmpeg -ss … -frames:v 1` 对照当前 pages。  
4. **句首噪声**：Qwen3 克隆音常见 burst→静音；TTS 后切 glitch，QA 再检。  
5. **软字幕用原稿**：时间可对齐音频，文字用 `script.json`，勿用 ASR 乱码当字幕。  
6. **封面必有**：无 cover = 未发片。  
7. **子代理**：任务开头写「先读 ppt-lecture-video/SKILL.md」。  
8. **改上游页图必重跑 compose + QA**；MP4 新于 QA 报告则拒绝发布。
