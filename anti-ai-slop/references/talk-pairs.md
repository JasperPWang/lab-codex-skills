# 讲稿写不下去时，挑两段对读

以下十二组从 104 份不同视频的字幕与 7 份图形学材料中选取。视频包括 99 份会议报告、4 份中文作者报告选段和 1 份第三方精读。图形学材料包括 1 份讲者公开转写和 6 份课件备注。样本偏重英文短报告，不能用来限定中文句长。表中是编辑判断，没有评定论文结果、现场语气或镜头质量。

挑最接近当前问题的一行。听众会在哪一步误解？哪句不能省？两个例子能得出不同改法就好，无需模仿措辞或按行套用。SlidesLive 时间取整到秒，在原页定位。课件按 PDF 物理页找，转写按英文词组找。

| 问题 | 回查位置 | 试着这样决定 |
| --- | --- | --- |
| 开头 | [DOGlove 21:30](https://www.bilibili.com/video/BV19SLizUEfa/?t=1290)、[Tac2Pix 17:45](https://www.bilibili.com/video/BV11GjR66EVd/?t=1065) | 第一次留住辨错软硬后的解释，第二次主动挪动接触点。两处原来都在中段。仅自写稿可考虑前移。 |
| 作者声音 | [无偏估计 第 4 页](https://cs.dartmouth.edu/~wjarosz/publications/misso22unbiased-notes.pdf#page=4)、[体渲染 第 2 页](https://cs.dartmouth.edu/~wjarosz/publications/misso23progressive-slides-notes.pdf#page=2) | 同一位作者可以从定义讲，也可以先说特效师遇到了什么。讲计算瓶颈时才需要那个工作场景。 |
| 读图 | [像素着色 03:42](https://slideslive.com/39027066/moving-offthegrid-scenegrounded-video-representations)、[有效秩 02:05](https://slideslive.com/39024423/effective-rank-analysis-and-regularization-for-enhanced-3d-gaussian-splatting) | 先指出颜色应跟着哪个对象走，或者直方图该往哪里移。没有方向性预期时让观众先读坐标。 |
| 转折 | [FreeNoise 02:21](https://slideslive.com/39019079/freenoise-tuningfree-longer-video-diffusion-via-noise-rescheduling)、[Splatter a Video 04:25](https://slideslive.com/39025311/splatter-a-video-video-gaussian-representation-for-versatile-processing) | 失败能解释下一步，就先让人看到局部清楚了，远处仍会变样。若失败指出简化相机的代价，把它放在讨论适用范围的地方。 |
| 理论 | [策略改进 03:00](https://slideslive.com/39026357/reinforcement-learning-gradients-as-vitamin-for-online-finetuning-decision-transformers)、[噪声插值 01:26](https://slideslive.com/39017338/how-i-warped-your-noise-a-temporallycorrelated-noise-prior-for-diffusion-models) | 前者问改变哪个量才会影响另一个量。后者追踪同一份噪声被哪两个像素共用。选择会影响理解的运算来展开。 |
| 演示 | [人形行走 02:56](https://slideslive.com/39027109/humanoid-locomotion-as-next-token-prediction)、[Omnigrasp 04:17](https://slideslive.com/39027840/omnigrasp-grasping-diverse-objects-with-simulated-humanoids) | 倒走前说训练排除了什么。大物体出场时交代另训过策略。让限定和它影响的动作出现在一起。 |
| 判断 | [路网 02:56](https://slideslive.com/39026979/evaluating-the-world-model-implicit-in-a-generative-model)、[小蓝圆 02:19](https://slideslive.com/39027240/emergence-of-hidden-capabilities-exploring-learning-dynamics-in-concept-space) | 平常会转弯，遇上绕路怎样？常规提示没生成，改变条件以后呢？各留一个能改变第一印象的对照。 |
| 听众 | [信号延迟 03:16](https://slideslive.com/39018623/addressing-signal-delay-in-deep-reinforcement-learning)、[额外观测 04:33](https://slideslive.com/39018907/privileged-sensing-scaffolds-reinforcement-learning) | 先分清训练与部署。听众熟悉控制时画出哪些网络被拿掉。初学者可以跟着机械臂摸索一次。 |
| 篇幅 | [布料子空间 17:23](https://www.bilibili.com/video/BV1Wz421r7HJ/?t=1043)、[网格图网络 05:30](https://slideslive.com/38954191/learning-meshbased-simulation-with-graph-networks) | 观众想看褶皱，解释为什么粗解之后还要细算。想问计算量，才展开网格密度如何随形变调整。 |
| 结尾 | [CLoSD 03:16](https://slideslive.com/39036536/closd-closing-the-loop-between-simulation-and-diffusion-for-multitask-character-control)、[抓取问答 32:35](https://www.bilibili.com/video/BV1GU75zZERq/?t=1955) | 短讲留在碰一下与出拳的区别。复现导向的精读还要讲真机输入怎样取得。 |
| 适用范围 | [体散射 第 35 页](https://kehanxuuu.github.io/vspg-website/static/pdfs/vspg_slides_with_notes.pdf#page=35)、[长序列 02:19](https://slideslive.com/39017971/never-train-from-scratch-fair-comparison-of-long-sequence-models-requires-datadriven-priors) | 固定采样次数和固定用时得分开讲。改了预训练条件，听众也要知道哪组对照得到了同样的机会。 |
| 第一人称 | [李沐读 ResNet 07:22](https://www.bilibili.com/video/BV1Fb4y1h73E/?t=442)、[Light Stage 3 bluescreen](https://www.pauldebevec.com/Research/LS3/#transcript) | 读别人的论文可以说我为什么先读左图。讲团队搭建装置的经历，保留原报告指代和来源。 |
