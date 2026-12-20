# Apple 系统色与 macOS 界面色

[离线色卡与取色](../assets/apple-colors.html) · 查值用下表。**默认仍按 [网页 UI 与审美](../SKILL.md) 的访达式雾灰蓝**。网页强调蓝 `#0769D3` 是本地适配，不能用下面的系统蓝或控件强调色直接替换。下表不新增主题，也不定义实验类别、误差或渲染颜色。

## Apple 官方设计参考

来源：[Human Interface Guidelines · Color / Specifications](https://developer.apple.com/design/human-interface-guidelines/color#Specifications)（[原始 RGB](https://developer.apple.com/design/human-interface-guidelines/color.md)）。按官方 RGB 三通道转换为 HEX，非截图采样。仅在需要对照系统色、深浅外观或增强对比度时查阅。参考值可能随系统和环境改变；原生应用优先使用语义 API，网页须核对实际背景上的对比度。

### 系统色

| 色名 | 浅色 | 深色 | 增强对比度（浅） | 增强对比度（深） |
| --- | --- | --- | --- | --- |
| Red | #FF383C | #FF4245 | #E9152D | #FF6165 |
| Orange | #FF8D28 | #FF9230 | #C55300 | #FFA056 |
| Yellow | #FFCC00 | #FFD600 | #A16A00 | #FEDF43 |
| Green | #34C759 | #30D158 | #008932 | #4AD968 |
| Mint | #00C8B3 | #00DAC3 | #008575 | #54DFCB |
| Teal | #00C3D0 | #00D2E0 | #008198 | #3BDDEC |
| Cyan | #00C0E8 | #3CD3FE | #007EAE | #6DD9FF |
| Blue | #0088FF | #0091FF | #1E6EF4 | #5CB8FF |
| Indigo | #6155F5 | #6D7CFF | #564ADE | #A7AAFF |
| Purple | #CB30E0 | #DB34F2 | #B02FC2 | #EA8DFF |
| Pink | #FF2D55 | #FF375F | #E7124D | #FF8AC4 |
| Brown | #AC7F5E | #B78A66 | #956D51 | #DBA679 |

### 系统灰阶（仅 iOS 和 iPadOS）

| 色名 | 浅色 | 深色 | 增强对比度（浅） | 增强对比度（深） |
| --- | --- | --- | --- | --- |
| Gray | #8E8E93 | #8E8E93 | #6C6C70 | #AEAEB2 |
| Gray (2) | #AEAEB2 | #636366 | #8E8E93 | #7C7C80 |
| Gray (3) | #C7C7CC | #48484A | #AEAEB2 | #545456 |
| Gray (4) | #D1D1D6 | #3A3A3C | #BCBCC0 | #444446 |
| Gray (5) | #E5E5EA | #2C2C2E | #D8D8DC | #363638 |
| Gray (6) | #F2F2F7 | #1C1C1E | #EBEBF0 | #242426 |

## macOS 界面语义色（本机实测）

依据 [AppKit NSColor](https://developer.apple.com/documentation/appkit/nscolor) 的语义。测量环境：macOS 27.2.1（26B131），分别在 Aqua、Dark Aqua 的 `performAsCurrentDrawingAppearance` 中解析以下属性，用 `usingColorSpace(.sRGB)` 转为 sRGB，RGB 四舍五入至 8 位。斜杠后为不透明度，未写即 100%。半透明值应叠加在对应背景上，不用合成后的灰色替代透明黑或白。

| 用途 | NSColor 属性 | Aqua | Dark Aqua |
| --- | --- | --- | --- |
| 控件强调色 | `controlAccentColor` | #007AFF | #007AFF |
| 系统蓝 | `systemBlue` | #0088FF | #0091FF |
| 内容选中（强调） | `selectedContentBackgroundColor` | #0064E1 | #0059D1 |
| 内容选中（非强调） | `unemphasizedSelectedContentBackgroundColor` | #DCDCDC | #464646 |
| 文字选择底色 | `selectedTextBackgroundColor` | #B3D7FF | #3F638B |
| 窗口背景 | `windowBackgroundColor` | #FFFFFF | #1E1E1E |
| 控件背景 | `controlBackgroundColor` | #FFFFFF | #1E1E1E |
| 主文字 | `labelColor` | #000000 / 84.71% | #FFFFFF / 84.71% |
| 次文字 | `secondaryLabelColor` | #000000 / 49.8% | #FFFFFF / 54.9% |
| 分隔线 | `separatorColor` | #000000 / 10% | #FFFFFF / 12% |

- 控件强调色受用户系统设置影响。内容选中与文字选择是不同用途；以上是特定环境的 API 返回值，不是 Apple 保证不变的常量，也不是访达玻璃侧栏叠加后的像素值。
- 更新时分别核对官方表与实测环境，同步更新离线色卡。不要因系统升级静默修改网页默认值。
