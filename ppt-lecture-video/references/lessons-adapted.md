# 改编自 video-production-skill 的教训（实验室版）

1. **路径以 job 为准**：TTS/合成读写 `jobs/<id>/`，勿写死脚本目录产物。  
2. **页数三对齐**：script / PNG / WAV 数量必须一致。  
3. **目视抽帧**：合成后 `ffmpeg -ss … -frames:v 1` 对照当前 pages。  
4. **句首噪声**：Qwen3 克隆音常见 burst→静音；TTS 后切 glitch，QA 再检。  
5. **软字幕用原稿**：时间可对齐音频，文字用 `script.json`，勿用 ASR 乱码当字幕。  
6. **封面必有**：无 cover = 未发片。  
7. **子代理**：任务开头写「先读 ppt-lecture-video/SKILL.md」。  
8. **改上游页图必重跑 compose + QA**；MP4 新于 QA 报告则拒绝发布。  
9. **讲稿与音色进门禁**：OCR 直读、套话、主持腔参考句由 `script`/`voice` agent 直接 FAIL，不要等人听成片才发现。  
10. **整库巡检**：一批任务收尾前跑 `qa_fleet.py`，按 `jobs/_fleet_qa.json` 修，不要只看最新一条。  
11. **制作中就停**：`pre_tts` 之后才能录音；前几页做 `spot`，听过再继续；发片前做首/中/尾 `sample`。不要录完全集再发现讲稿不能用。
12. **论文 PPT 先过内容和呈现**：精简 RAC 只锁视觉。流程图要独占页面，定量表、定性结果、消融各自成页，标题写成结论。八页子弹提纲不够。见 `references/paper-ppt-process.md`。
