# 资料取舍

以下笔记把外部建议当作待试的编辑办法。来源包含个人经验、厂商材料与开源指令，不能据此推断作者身份、检测器准确率或观看效果。沿用项目自己的事实、授权和风格。无需安装这些仓库、运行仓库脚本或上传原稿。

## X 上的七份材料

链接指向可读的公开存档或转载。转述的观点只归给可辨认的原作者，汇编和转译另标。

| 原文线索 | 值得试 | 到哪里停 |
| --- | --- | --- |
| [Addy Osmani，Good writing](https://threadnavigator.com/thread/2130198795678015606/) | 尝试把段落搬到相邻文章，检查连接词后面有没有推理 | 术语、定义、过渡和固定操作允许复用 |
| [Hewar，How I unslop design](https://threadnavigator.com/thread/2133864530132214094/) | 把强调层暂时关掉，回到内容、字体和视觉主次 | 筛选状态、可发现性和键盘焦点不能牺牲 |
| [龙海，写作分工](https://threadnavigator.com/thread/2126234083684704454/) | 从实际改稿中找出作者会坚持的判断和常见删改原因 | 不替作者编故事，不把私人对话外发做样本 |
| [Yangyi 转译 Nicolas Cole](https://threadnavigator.com/thread/2097135169492971529/) | 区分办事的文字和表达看法的文字 | 操作提示追求清晰，没必要处处展示个性 |
| [刘老板，编辑方法汇编](https://zetaknow.com/post/x-2136398479434055852) | 第二位读者暂时不看写作过程，直接复述 | 单人自读须如实标注，不采信未经核实的模型排名 |
| [PJ Ace，影片制作回顾](https://threadnavigator.com/thread/2002777819903062060/) | 拆镜头看视线、对象和空间怎样接起来 | 不为技术演示套戏剧节拍 |
| [ElevenCreative，制作建议](https://threadnavigator.com/thread/2119797492082696564/) | 分别检查光线、接触和动作声，再看合起来是否成立 | 厂商建议不能改变原片静音约定，也不能当效果验证 |

## 十八个开源项目

### 语义和作者声音

- [Humanizer-zh](https://github.com/op7418/Humanizer-zh/blob/main/SKILL.md) 与 [Humanizer](https://github.com/blader/humanizer) 提醒编辑在改句前核对语义，改后找回具体立场。对中文科研材料，先保住否定范围、量词和情态。保留讲者有依据的迟疑，删去凭空加的感慨。
- [Stop Slop](https://github.com/hardikpandya/stop-slop/blob/main/references/structures.md) 适合定位反复出现的对偶与固定节拍。[Avoid AI Writing](https://github.com/davidcogan/avoid-ai-writing) 适合回到文种判断。反例是方法 A 和 B 的真实差异，或为避免歧义必须重复的术语，不能按词表删。
- [Unslop Academic Writing](https://github.com/KalarisLabs/research-agent-skills/blob/main/skills/unslop-academic-writing/SKILL.md) 让论点回到证据。其扫描器只能找疑点，数字密度不足以判定推导或讨论质量。[Slopkit](https://github.com/ehmo/slopkit) 启发分开起草与质疑，保留主编逐处裁决。

### 口播、剪辑与声音

- [Creator Pipeline](https://github.com/NanmiCoder/creator-pipeline/blob/main/skills/web-video-presentation/references/SCRIPT-STYLE.md) 有助于识别假熟络与凭空卖关子。舍弃统一句长和数字占比。长条件可以分气口，不能拆散适用范围。
- [Video Scriptwriter](https://github.com/SterlingChin/video-production-skills/blob/main/skills/video-scriptwriter/SKILL.md) 强调试讲和按真实样例校对。只用获准的参考，样音不等于仿声许可。
- [Video Editing Skills](https://github.com/iuliacodau/video-editing-skills/blob/main/skills/scriptwriting/SKILL.md) 提醒按意思剪。另一个可行选择是静下来让人看一遍完整动作，别为留存率定时插悬念。
- [Speech Studio](https://github.com/timoncool/speech-studio/blob/main/README.zh.md) 的片段管理可转成稿件版本与音轨对应检查。试读过旧版不代表听过重录版。

### 网页与幻灯

- [Impeccable](https://github.com/pbakaus/impeccable) 把构图批评和可用性核查分开。[Frontend Design Deslop](https://github.com/samber/cc-skills/blob/main/skills/frontend-design-deslop/SKILL.md) 提醒从任务重建主次。删掉说明之后要重新走一次真实操作。
- [Frontend Design](https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md) 鼓励有明确取舍的设计。[研呈](https://github.com/hanekawaichi37/academic-ppt-design-skill/blob/main/skills/academic-ppt-design/SKILL.md) 把取舍落到内容和听众。项目已有克制的学术母版，就让讲解对象变化，别强换风格。

### 图像与运动

- [Visual Skills](https://github.com/smixs/visual-skills/blob/main/image/references/de-slop.md) 启发检查物体所在的具体环境。不要按数量添磨损或假瑕疵，科研图保留证据。
- [Motion Studio](https://github.com/flaviorg/motion-studio) 启发用关键帧拼图查构图跳变，随后仍须按原速检查接触、遮挡和动作连续性。
- [No Slop Motion](https://github.com/ferndesk/no-slop-motion/blob/main/skills/no-slop-motion/SKILL.md) 让标注运动保持同一含义。[Pro Motion Graphics](https://github.com/saisandeep17/pro-motion-graphics-skill/blob/main/SKILL.md) 提醒关注时间和运动曲线。讲物理时轨迹取决于几何和求解，不能给落体统一套弹性缓动。

讲者样本与以上资料分开计算。参见[真实报告中的分歧](speaking.md)和[复核示例](review.md)。
