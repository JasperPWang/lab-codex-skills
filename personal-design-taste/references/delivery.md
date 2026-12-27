# 成品交付：先按用途选规范，再按成品验收

入口只读一次。按用户目标选一条主路径，只为实际涉及的部分追加专项规范。先读对应正文，不能只看 Skill 名称和介绍；已经读过且未变化的内容不重复加载。下游链接回这里时继续当前任务。遵照运行环境的工具要求，通用制作工具解决怎么做，不替代用户对内容与设计的要求。

## 制作前

先从上下文、项目和原件确认用途、受众、交付格式、已有模板、硬约束、证据及验收办法。已明确的偏好直接执行。改稿以原件和指定范围为准，保护原文件和已批准内容。只读、摘录与转录不触发重排；纯格式转换保留内容。制作、验证均不意味着获准上传、发布或更新 Notion。

新写、实质改稿、系列制作或评审“AI 味、空泛、像套模板”时，读一次[去 AI 味](../../anti-ai-slop/SKILL.md)及当前媒介所需的小节，核对核心判断与证据，再决定表达和构图。交付时回看改动处：信息是否更准确、理解是否更容易、哪些必要限定仍在？同批作品再横向看一次。已有专项复核可兼做，不新增表单或对原件做越界编辑。

| 用途 | 按需读取和执行 | 成品要回答的问题 |
| --- | --- | --- |
| 新建 PPT / 幻灯 / 汇报 | [默认母版](../../ai-research-workflow/SKILL.md#默认-ppt-模板)。先打开 Academic Template 原件，检查实际版式。指定其他模板或编辑旧稿则用对应原件 | 母版、字体层级、同级有序和无序缩进、可编辑性是否保留？是否避开了内置 Comparison？ |
| 本人实验组会、研究进展、改进汇报 | [实验组会](../../group-meeting-poster/SKILL.md#实验改进组会汇报)，默认五章而非固定五页。图表核对方法、运行条件和原始输出 | 先讲清方法和公式再给结果了吗？章间过渡、仅加粗的文字强调、三线表、同位置局部对照是否符合约定？ |
| 论文汇报、文献整理或海报 | 论文讲解读 [论文汇报](../../nature-paper2ppt/SKILL.md)，Marp 路线读 [paper-to-slides](../../paper-to-slides-skill/SKILL.md)。明确要海报才走 [Poster](../../group-meeting-poster/SKILL.md#文献-poster) | 论文身份、单位、原图和结论是否可追溯？文献 Poster 才按每页主题、6–8 篇等要求验收，不套到普通 PPT 或单篇精讲 |
| PDF | [PDF](../../pdf/SKILL.md)。先区分独立报告、投屏稿、论文、海报和已有文件转换。PPT 导出沿用同一份已核对的源稿，不能另排成报告。PDF2zh 导入修复按[专用流程](../../paper-pdf2zh-notion-import/SKILL.md) | 逐页回读，有无乱码、空白、裁切、重叠、断表、字体替换或来源错位？导出是否与源稿一致？ |
| 论文、报告与文档 | 论文按[论文写作](../../academic-paper/SKILL.md)，中文正文按[中文技术写作](../../chinese-technical-writing/SKILL.md)，综述按[综述构建](../../survey-builder/SKILL.md)，实验报告按[实验报告](../../experiment-report-writing/SKILL.md)的证据要求 | 术语、数字、公式、图表和引文能否逐项回到来源？区分预测、观察和推断。实验过程留服务器；用户确认迭代或明确指定才写 Notion |
| 科研图、渲染与定性对比 | [素材来源](../../research-dev-standards/references/scientific-figure-assets.md)，方法图优先 [PaperDraw](../../paperdraw/SKILL.md)，定性比较读[差异区域](../../research-dev-standards/references/qualitative-difference-regions.md) | 能否回溯实际数据、计算和渲染？最终栏宽下能否看出该看哪里？ |
| 网页与实验可视化 | [网页 UI](../../web-ui-design/SKILL.md)，实验页面再读[查看器](../../research-viewer/SKILL.md) | 实测主要交互、不同视口及适用主题；对照实验画面，主题切换不能改变证据 |
| 视频、动画与课件 | [科研视频](../../research-video-direction/SKILL.md)，课件再读 [PPT 讲解](../../ppt-lecture-video/SKILL.md)。学术 Demo 按[专属规范](../../research-video-direction/references/academic-demo.md) | 播放最终文件，核对镜头、原始帧、字幕、音轨和切点；英文静音 Demo 不套到中文讲解 |

有视觉设计时按[个人设计审美](../SKILL.md)检查层次和密度。已有风格、明示例外和交付硬约束优先；纯文字任务不为套用审美而改结构。涉及科研实验分析、论文审查或重大代码变更时，另遵守当前环境的独立复核要求。

## 交付前

1. 先核对任务要求和证据，再检查实际文件。PPTX、PDF 用下列[只读脚本](../scripts/check_delivery.py)做结构检查；命令以本技能根目录为基准，脚本可从任意目录运行。新建默认模板的实验组会示例：

   ```sh
   python3 -B scripts/check_delivery.py report.pptx --meeting --pdf report.pdf
   python3 -B scripts/check_delivery.py paper.pdf
   ```

   普通默认 PPT 用 `--academic`，自选模板用 `--template PATH`，原稿局部编辑不强加新母版。组会仅在用户明确限制篇幅需要合并过渡页时将 `--meeting` 换成 `--academic` 并人工核对章序。只交 PPTX 则省略 `--pdf`。按明确要求加 `--pages N`、`--min-pt N`。无指定字号底线不凭空设限。脚本非零退出须修复或报告阻塞，不能换掉失败参数来过检。
2. 逐页渲染最终 PPTX 与实际交付的 PDF，看缩略图顺序和正常投屏或阅读尺寸。核对母版对照、字体替换、实际字号（含继承）、缩进、可编辑对象、图例、留白、表格分页、遮挡和结果完整性。结构检查只识别部分特征，不证明原模板的制作过程、继承字号、视觉质量或科学正确性。网页、视频检查真实运行和导出效果。
3. 发现问题直接修正，重新导出并复查受影响内容和前后衔接；分页或母版变化复查全稿。交付说明简述实际检查过的版本、范围与未验项，不把检查清单印进成品。无法验证的交付物标明限制，不能要求用户再次提醒才继续修复。
