# C 线视觉：RAC 变体（实验室偏好）

母版参考：`refs/顶会科研汇报 Slides/08_RAC_Animatable-Categories_CVPR2023.pdf`

## 保留自 08RAC

- 画布 **1920×1080**，纯白底
- **无深色顶栏**
- 标题：**Times New Roman Bold**，黑色，左对齐，约 64–73pt
- 正文/标注：Times / Arial，黑色；强调用 bold，少用彩色 UI
- 配图：直角矩形，**无阴影、无圆角卡片**
- 页码：右下角黑色小号数字
- 幻灯文字默认 **英文**

## 相对 08RAC 的修改（用户偏好）

- **不要**底部黑底白字 caption bar
- 底部 takeaway 用 **虚线矩形框 + 黑字**（白底）
  - 线型：黑色 dashed，约 2–3px
  - 框内：Times/Arial 黑字，可 1–2 行总结
  - 左右留白，不要紧贴画布边缘

## 布局硬约束（防遮挡）

- 标题带 / 正文带 / 配图带 / 底部虚线 takeaway / 页码：**互不重叠**（生成脚本 `claim()` 检测）
- 配图底边必须高于 takeaway 顶边（留 ≥20px 间隙）
- 左右分栏时中间留 gutter；图内自带 caption 不要再叠一层大字
- **禁止**对 PDF 整页截图当插图（易带入论文标题/作者残字）
- 优先：arXiv HTML/LaTeX 源图 → 作者页/项目页原图 → PDF **embedded** 图；Neural VSF 目前无公开 arXiv TeX，用 embedded + 作者页 overview

## 禁止（曾出错的风格）

- DiffCloth/Yunuo 深灰顶栏 + 蓝色衬线标题
- 奶油底、橙色卡片、大面积圆角灰底块
- 黑底白字底栏（改用虚线框黑字）
- 中文大标题抢视觉（旁白中文即可；画面英文）
- 元素互相遮挡、图压字、字压图
