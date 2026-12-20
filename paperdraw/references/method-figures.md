# 论文方法图范例索引

先看本次指定的参考，再按下表打开用户收录的论文原图（含论文链接），缺少适合的结构时先补查其他论文原图。概念重绘和版式候选仅补充结构思路，不默认借用其配色、字体或生成的图像。未打开的图明确标为未核对。

## 查看本机收录的图

在本技能目录运行 `python3 -B scripts/reference_index.py`，默认只列出随包的个人收藏原图（Any4D 图 3、图 1），不包含下表仅通过链接收录的原图。加 `--include-alternatives` 才会追加 Sivia 概念重绘及 draw.io 版式备选。两种模式均可加 `--html /path/to/new-preview.html` 生成单文件本地预览。输出留在本机，尊重各来源的许可与署名要求。

Sivia 以[当前索引](../../sivia/upstream/knowledge-base/index.json)里 `eligible_reference` 为真的记录为准，检查图像摘要并去重；入选不代表用户认可。草稿、历史归档、展示副本都不能通过遍历目录自行加入。核对全部安装资源时用 `--include-alternatives --strict`。索引只解决选图范围，仍需打开图片核对画法。预览中的编号供本次浏览，长期记录使用作品名、图号和认可的具体维度。

## 已有偏好

| 需要判断的维度 | 先看哪里 | 借鉴哪些做法 |
| --- | --- | --- |
| 多输入、共享处理与分支 | Any4D [图 3 方法总览](../../sivia/references/any4d/overview.png)和[原图说明](../../sivia/references/any4d/style-reference.md) | 相同结构对齐，可选输入有边界，分支对准对应结果。对照[图 1](../../sivia/references/any4d/teaser.png)理解成果图与方法图的区别 |
| 多阶段组织 | [Terra 的方法图](https://arxiv.org/abs/2510.14977) | 条件、生成与监督的层次，按实际任务保留适用的阶段 |
| 流程图配色 | [Gaussian Garments 图 2 至图 4](https://arxiv.org/abs/2409.08189) | 紫、粉、黄在阶段、模块与参数中的分工。具体角色、色值与透明度查[共享色表](../../research-dev-standards/references/research-color-palettes.json)的 `gaussian-garments-v1`，不把这种偏好推及场景纹理 |
| 排除项 | PaperDraw 的 `docs/attention-figure-1.png` 和 Sivia 的 `cases/latent-diffusion/figure.png` | 这两张具体范例不再作为论文流程图的默认候选。未确认原因，不据此排除整个方法、色系或论文类别 |

## 按科学关系查找的备选范例

这些是可借鉴的画法，收录不代表个人认可。先看适配的一两张，检查原图能否支持所选的画法。

- 有控制、读写或回传时，比较[分层路由图](../../drawio-diagram-builder/assets/reference-images/topconf-memory-routing.png)的主干与侧支，以及[知识挖掘图](../../drawio-diagram-builder/assets/reference-images/topconf-knowledge-mining-pipeline.png)怎样把重复计算放到同一轴上。
- 总图里某个操作需要展开时，看[整体框架与局部模块](../../drawio-diagram-builder/assets/reference-images/topconf-ccf-adapter-architecture.png)。多阶段数据构造可参考[分阶段训练](../../drawio-diagram-builder/assets/reference-images/topconf-handdrawn-rl-pipeline.png)的分组。
- 三维结构、多视角与几何估计，查看 Sivia 的 [VGGT](../../sivia/upstream/knowledge-base/overview-hot-domains-2025-26/pairs/cvpr25-vggt/figure.png)、[MegaSaM](../../sivia/upstream/knowledge-base/overview-hot-domains-2025-26/pairs/cvpr25-megasam/figure.png)、[Neuralangelo](../../sivia/upstream/knowledge-base/cases/neuralangelo/figure.png) 和相邻的 `prompt.txt`。其余看[案例索引](../../sivia/upstream/knowledge-base/README.md)。案例库含概念重绘和审阅草稿，不能作为研究结果。
- 已有参考还缺关键结构时，查 [PaperDraw 的首图示例库](https://github.com/xzx34/PaperDraw/tree/5de7daa9ecdf3330607050f0fb92587243514d58/kinds/first-figure/pool)及其出处。新增图先核实公开许可，个人项目素材留在原项目。

## 复用 PaperDraw 的工作方法

本地整理依据为 [xzx34/PaperDraw 的固定版本](https://github.com/xzx34/PaperDraw/tree/5de7daa9ecdf3330607050f0fb92587243514d58)，重点是 `STANDARDS.md`、`kinds/first-figure/guide.md`、`ORGANIZER.md` 和 `roles/proofreader.md`。选样、精修、校对各自解决不同问题。多个版本要比较构图，校对要回到事实和版面。

原版的 `scripts/printpage.py` 可从 HTML 排版稿导出 PDF 与预览，`scripts/sheet.py grid` 可生成同尺度选样页，`scripts/figcheck.py` 可检查单页 PDF 的字号、内嵌字体及重叠。需要这些工具时再取上述版本，按其依赖说明配置隔离环境。原版完整调度涉及外部模型、并行会话和材料共享，参考适配不包含这些连接。不要沿用上游 `artist.py` 或 `illustrate.py` 的生图路径替代[可计算或可渲染的科研素材](../../research-dev-standards/references/scientific-figure-assets.md)。
