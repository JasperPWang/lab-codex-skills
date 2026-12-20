# 论文讲解中的取舍

按眼前的写稿问题选一例。下面记录的是对具体段落的解读。换了听众和讲解目的，同一个细节的分量也会变。

## 第一人称到底在说谁

原讲者说团队试了什么，译讲就保留这段经历。读别人的论文时，可以让听众听见自己怎样改变了看法。比如讲 [Neural VSF 图 3](https://motion.cs.illinois.edu/papers/ICRA2025_Han_NeuralVolumetricStiffness.pdf#page=4)，刚报完作者就接“我们研究的是”，听者容易以为讲解者参加了实验。可以换成这段读图示例。

> 我第一眼看，连绳子折回去的这一截都找到了。可我再对着原图看了一遍，绳子怎么宽了这么多？

随后交代作者用三种摆法评估。图中的一条绳子帮助理解指标，不能独自解释三种摆法的平均成绩。

## 同一张表，讲到哪一行

[许华哲讲奶盒](https://www.bilibili.com/video/BV16r86zrExM/?t=1454)时，指间稍微放松，盒子能转又不能掉。[张寒讲同一个动作](https://www.bilibili.com/video/BV19SLizUEfa/?t=1624)时，请人设想指尖没有反馈，怎样决定该松多少。前者适合边看边跟着做，后者让人想知道没有反馈时得多花多久。

- 解释动作时，横着提起、略松、再握紧，暂不读表。
- 讨论反馈的帮助时，交代成功条件。盒子转过 45 度并放进容器才计成功。两种反馈都有时十次全成，两种都没有时成功四次。
- 比较哪种反馈更好时，补回只给力反馈的一行。它成功九次，平均 18.92 秒，比两种都给的 19.89 秒短。成功次数和平均用时给出不同排序。十次试验不支持断言谁总会赢。[DOGlove 图 9、表 III](https://arxiv.org/pdf/2502.07730#page=9)

## 一句口头话，能删哪些字

[李沐读 ResNet](https://www.bilibili.com/video/BV1Fb4y1h73E/?t=441)时，先分清训练、测试和网络深度，再指出深网连训练误差都更高。清理重复语气词时，留下听众的预期和推翻预期的那条曲线。单加“反而”造不出惊讶。

[卫振宇的问答](https://www.bilibili.com/video/BV1GU75zZERq/?t=1954)里，真机怎样取得物体形状和仿真里只给半边点云，紧挨着说。剪短时可以省掉部分求解过程，必须让人听出哪一个试验在仿真里。必要时把问答里补出的前提移到结果前。

## 哪一段值得加长

[MeshGraphNets 短报告](https://slideslive.com/38942254/learning-meshbased-simulation-with-graph-networks)在 01:32 左右用折布解释网格相邻和空间靠近。[长报告](https://slideslive.com/38954191/learning-meshbased-simulation-with-graph-networks)还在 05:27 左右解释怎样指定局部网格疏密，07:41 回看网格是否跟着褶皱改变。加长一段方法时，找出它能让人多看懂的那次比较。只有复现时才用得上的配置可以留给讲义。

## 什么时候该让旁白停下来

[弦音仿真演示](https://slideslive.com/39028734/differentiable-modal-synthesis-for-physical-modeling-of-planar-string-sound-and-motion-simulation)在 03:09 前后先交代哪一声是参考，再让听众听。要判断声音，先让观众听见它。字幕间隔不能证明原声也停了，剪辑前回听原音轨。

例如讲 [InterPet4D](https://interactive-intelligence-lab.github.io/InterPet4D-Homepage/)，回放静音只改变观众收到的信息。要说模型是否用得上录音，应看[表 8](https://arxiv.org/pdf/2607.10287#page=23)中身体和手都保留、只拿掉音频的比较。要说真狗靠口令还是手势行动，还需要现场分开给提示。说出每一段能回答的问题，别让几段相似的画面互相替代。
