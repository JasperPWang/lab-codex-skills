---
name: ai-research-workflow
description: Coordinate user-led and autonomous research across projects. Use for 科研选题、第一性原理分析、理论问题、连续调参无新认识、项目启动或恢复、Idea、跨领域创新、研究方案与实验设计、现象诊断、方向取舍、阶段复盘, related work, baseline reproduction, datasets, evaluation and handoff.
---

# AI Research Workflow

基于既有科研工作流调研报告组织的跨平台入口。历史源文档保留在飞书：
<FEISHU_OR_LARK_URL>

Authorized platform document writes must also use [`research-doc-workflow`](../research-doc-workflow/SKILL.md) plus the matching platform adapter (`feishu-doc-workflow`, `notion-doc-workflow`, or `obsidian-doc-workflow`). The source of a workflow may be Feishu, but the destination is selected from Feishu, Notion, or Obsidian according to the user's current URL or explicit instruction.

## 科研决策入口

用户提出想法和 Agent 自主研究都先按[通用科研规范](references/research-principles.md)判断当前节点。选题、方法设计、重要实验结束、遇阻和阶段复盘主动回答三问；每个项目按[本领域（具体子领域 → 各级上位问题）→ 近领域 → 跨领域 → 回本领域验证](references/research-principles.md#按问题逐层向外找)递进，不把三者当备选。执行已确定的小试沿用已有依据，不重开流程。按需进入以下分支：

- **方向与 Idea**：用 [scientific-problem-discovery](../scientific-problem-discovery/SKILL.md) 对齐长期目标、科学问题和工程任务。先发展想法，再判断相对最近工作的可验证差异。出现反证、目标偏移或准备转向时重新对齐。 没有实验现象时从理论前提、任务关系或新能力发展问题，不先要求实验结果。
- **具体子领域的创新与基线选择**：优先检查[父领域通用方法向下迁移](references/research-principles.md#优先路线父领域通用方法向子领域迁移)。从各级上位问题寻找可用能力，先让原方法充分发挥；用迁移中的意外成败发现新问题，查清机制后再决定是否改造。适用于视觉、图形学等各研究方向。
- **具体失败或异常**：先按[现象诊断](references/observation-to-problem.md)核验、查证和区分原因。原因未明先诊断，不先选技术再寻找问题。定位失效环节不等于解释机制。
- **准备实验或决定去留**：按[科研开发与实验设计](../research-dev-standards/SKILL.md)预设对照、不同预测及结果分支。授权内主动检查和提出建议；自动化研究流程不替用户决定目标或扩大预算。 续跑、扩投入或停滞时先做[跨轮次检查](references/research-principles.md#跨轮次检查)，不默认下一步一定是写代码。

## Related-Work Evidence for Design

When scouting research directions or evaluating a joint task, use [从任务交叉发现科学问题](../scientific-problem-discovery/references/mechanisms.md#方向三从任务交叉发现科学问题). Look for failures that separate task metrics miss. Check precedents for the joint setting as well as its parts before judging the contribution.

For consequential choices, use [evidence and decision checks](references/evidence-decisions.md) to identify what could reverse the decision, assess source independence and specify the smallest discriminating test.

For each new or substantially revised method or experiment design, even without a failure, combine [classical, frontier and cross-field search](references/research-principles.md#经典前沿与跨领域探索) with the [related-work evidence requirements](references/observation-to-problem.md#2-核查相关工作方案设计前的必要步骤). In the design itself, identify the closely related papers and verified official repositories consulted, what each contributed, and any gaps remaining after targeted follow-up search. In the experiment card, put `参考依据与缺口` under `对照与基线` as specified by [`research-dev-standards`](../research-dev-standards/SKILL.md).

For a research idea or novelty question, use [先发展 Idea，再核查新增贡献](../scientific-problem-discovery/SKILL.md#先发展-idea再核查新增贡献) and its five-part answer order. Clarify the user's hypothesis before judging it. Before claiming novelty or recommending implementation, check project records and primary sources online as above. Reuse verified components and official implementations where appropriate. State exactly which claims the prior evidence covers; shared components alone do not settle the question.

**Cite related work in the conversation when proposing or revising a research method.** Put clickable links to the directly relevant papers and verified official repositories next to the design choices they informed. For a short reply, a compact `参考依据` block is fine if each source is explicitly mapped to a choice. Say what is borrowed or adapted and what is our own hypothesis. Include these citations in the chat even when the full design is saved elsewhere; a link to the design document alone does not suffice. If targeted follow-up search leaves a key choice without a verified source, state the gap in the chat and mark the choice as provisional where it depends on that evidence.

## Project-Centered Workflow

For a new project, an existing project's organization, baseline reproduction, or dataset intake, read [`references/project-workflow.md`](references/project-workflow.md). It owns the project-level relationship between Related Work, Reproduction, Datasets, Ideas, Evaluation, Experiments, and Handoff. Use the linked templates as starting points and fill only evidence-backed fields.

At project kickoff, create `related_work/README.md` in the research project root and link it from the project entry. If an equivalent directory exists, use its index (add a README there only if it lacks an index). All repositories for the same research project share that one index. Whenever a paper informs method design, baseline selection, or evaluation, update its entry in the same task with the specific decision it informed.

Keep the project as the main entry. Map existing pages/files first; add missing responsibilities without moving or duplicating established records. Experiment reports remain under `experiment-report-writing` (on the project server by default; Notion only for a user-confirmed iteration or milestone, or an explicit write request), source-data protection under `research-dev-standards`, paper cards under `paper-card-delivery`, and full surveys under `survey-builder`. A compact project-related-work matrix does not require a full survey or a full deep dive for every paper.

The project's task-organized Notion Related Work page can seed the local index; it is not a prerequisite or a mirror. Keep verified local additions even if Notion lags. When authorized, use the project's separate Notion `Integrations` document for question-driven discussions across tasks, not as a second paper inventory. See [Notion 与本地索引](references/project-workflow.md#notion-与本地索引).

When collecting or organizing local Related Work materials, apply the user-approved Related Work organization standard v1.0 (2026-10-18) in [`project-workflow.md`](references/project-workflow.md#本地文献目录与文件命名): full category names, year-prefixed full-title paper folders, full-title PDF filenames, and both the original paper-source archive and its untouched extraction under `source/`. This is the default for new intake and requested material completion, not authorization to rename existing collections or backfill the historical library automatically.

For every paper intake, actively search official paper/project pages, submission attachments, and available arXiv versions for supplementary material and appendices. Save available supplements alongside the paper and record whether they were acquired, embedded, not found after checking, or blocked. An unchecked or inaccessible supplement is not evidence of absence; do not call the source package complete with that check unresolved. See the supplementary-material section in the same reference.

Also verify official implementation availability and release scope. When actual code is available, download it under the paper's `code/<repository-name>/` (or link an existing matching snapshot), separately from LaTeX `source/`. Record the official URL, license status, actual commit/tag, local path, and acquisition status. Preserve the canonical `w.o. code` / empty repository / implemented repository distinction, noting partial releases and access failures separately. Collection does not authorize installation, execution, or automatic weight/dataset downloads; see the code-acquisition rules in the same reference.

## 默认 PPT 模板

无论从哪个工具新建、改稿或导出 PPT，先按[交付入口](../personal-design-taste/references/delivery.md)选用途，交付前用其中的脚本和放映检查复核实际成品。从该入口进入时直接执行本节。

新建 PPT 时，默认从 Mac 上的 `~/Documents/PPT/Academic Template.potx` 创建可编辑的 `.pptx`，另存为本次汇报，不覆盖模板，也不用缩进试调副本。沿用母版的字体和列表层级（有序、无序缩进一致），不使用内置 `Comparison` 版式。用户指定其他模板时按指定模板；编辑已有演示稿时保留其设计，除非明确要求换模板。若当前机器取不到原模板，先定位可访问的同一份模板或请用户提供，不用仿制版冒充。

实验组会汇报默认做可编辑 PPT。按[组会汇报的五章结构与过渡页](../group-meeting-poster/SKILL.md#实验改进组会汇报)组织，先讲清方法设计与核心公式，再展示实验结果。只有明确要求 Poster 时才制作海报。

## 实验可视化入口

继续重要研究项目并开始检查基线、方法迭代或关键实验结果时，使用 [`research-viewer`](../research-viewer/SKILL.md) 检查已有网页并按需建立或更新实验可视化入口。按研究目标划分项目；多个方法仓库可属于同一项目，服务器只表示执行/存储位置。默认统一导航、各项目独立空间、共享查看器，资产留在对应服务器。随当前项目推进接入，不批量启动其他项目，也不为纯文献或代码问答强制建站。

首次接入按该 skill 的 onboarding 流程完成一个真实案例的闭环，后续关键实验链接 run/索引版本、覆盖范围和实际检查过的典型/失败案例。网页承担可检查证据，既有实验报告承担结论；观察到现象后仍走原因分析与相关工作核查。

## Canonical Paper Card Gate

Whenever a workflow will create, normalize, audit, or sync paper cards, first use [`paper-card-delivery`](../paper-card-delivery/SKILL.md). That skill is the canonical source for paper-card verification, fixed format, image/caption rules, and validation. This router must not finalize a paper card from its local summary rules alone.

## Canonical Paper Deep Dive Gate

Whenever a workflow will create, audit, repair, or route a single-paper deep dive, use [`paper-deep-dive`](../paper-deep-dive/SKILL.md). That skill is the only delivery standard for what counts as a completed deep dive: one main page with a paper-like opening block and the complete `原文中译稿`, and no `精读稿` unless the user explicitly requests it in the current task. Source-fidelity formulas, captions, references, and target-platform read-back verification still apply. This router may choose the skill stack, but it must not add a `精读稿` or call a partial manuscript complete.

## Canonical Chinese Technical Writing Gate

Whenever a workflow will produce Chinese reader-facing research notes, Notion/Obsidian/Feishu pages, paper-card prose, deep-dive notes, survey summaries, or meeting/daily-review text, also use [`chinese-technical-writing`](../chinese-technical-writing/SKILL.md). Keep English for names, acronyms, code, formulas, datasets, and exact source text; translate ordinary technical concepts into Chinese.

## Good Research Operating Loop Gate

For research planning, paper reading, survey work, experiments, reproduction, and writing, treat the workflow as a loop that improves judgment:

1. Problem choice: state why the problem matters, why it generalizes beyond one narrow trick, and why the next attack is simple enough to test.
2. Ownership: distinguish the user's own reasoning from advisor framing, paper framing, social-media framing, and AI-generated framing.
3. Forecast: before reading the result, asking a mentor, or running an experiment, write the expected outcome and the reason.
4. Correction: after evidence arrives, write what belief changed and what remains unknown.
5. Speed: prefer the path that discovers wrong assumptions fastest: one-command run, one-command plot, reproducible config, small data slice, or single-batch overfit check.
6. Output inspection: quantitative metrics often do not reflect whether a method is actually better. Inspect the phenomenon the method claims to change—raw outputs, failure cases, visual samples, geometry, and other qualitative artifacts—and place it beside the metric. A metric can rise while that phenomenon gets worse, or drop slightly while it gets better. Do not keep, drop, or scale a method on the metric movement alone. The binding wording is in [`research-dev-standards`](../research-dev-standards/SKILL.md) under the research loop.
7. Baseline pressure: before claiming a method advantage, tune baselines, run ablations and compare against the simplest strong alternative. A theoretical claim needs a derivation with assumptions and boundaries, not a token training run.
8. Research notebook compression: preserve experiment findings, insights, code progress, failed runs, and next steps in a form that can be compressed weekly or reused in Notion/Obsidian/Feishu/paper assets.
9. Focus budget: protect the main research line; give wandering, new fields, and speculative ideas a bounded exploration budget unless evidence justifies a pivot.
10. Communication asset: convert useful understanding into an explanation, tool, code snippet, paper card, durable research page, or draft paragraph.

Do not turn this gate into a long questionnaire. Use it to catch missing reasoning before choosing a downstream skill.

## Mechanism Review Gate

Before routing any paper card, deep dive, survey, or paper-discussion artifact to durable delivery, perform a mechanism review:

1. Reconstruct the strongest version of the authors' or field's logic before criticizing it.
2. Name the concrete bottleneck and its proposed causal explanation.
3. Identify the key assumptions and their falsifiable predictions.
4. Trace `design -> changed information/constraint/optimization -> expected effect`.
5. Locate the decisive experiment, control, or ablation rather than relying on aggregate improvement alone.
6. Test whether a simpler alternative explanation remains viable.
7. Predict what should happen when a key module is removed, replaced, or minimized, and where the assumptions should fail.
8. Formulate the smallest credible alternative and the next experiment that would discriminate between explanations.

Keep `作者声称`, `实验支持`, `我们的推断`, and `尚未验证` distinct. Use this gate to decide whether the current output is only a summary or demonstrates actual understanding; do not expose it as a mandatory questionnaire or repeat the same headings in every document. Let `paper-card-delivery`, `paper-deep-dive`, and `survey-builder` compress the reasoning into their own artifacts and completion checks.

## Lab-Native Integration Principle

Personal lab skills own final deliverables. Downloaded / vendored skills are
method libraries unless the user explicitly asks to run them as standalone
workflows.

- For durable document work, final structure, hierarchy, images, captions, formulas, links, and verification are controlled by `research-doc-workflow`, its selected platform adapter, and the task-specific personal skill.
- For paper deep dives, route final delivery through `paper-deep-dive`. Borrow `nature-reader` ideas such as block-level source
  maps, original / Chinese correspondence, figure/table placement, terminology
  consistency, and uncertainty notes, but convert them into the required package: one main page with the complete `原文中译稿` and no default `精读稿`. Do not publish a partial manuscript, an English child page, or a `精读稿` as the finished deep dive unless the user explicitly requests that extra artifact.
- For surveys and literature organization, borrow `deep-research` ideas such as
  research-question clarification, source verification, contradiction checks,
  synthesis, and gap analysis, but convert them into the user's literature tree,
  challenge-insight tree, novelty tree, paper matrix, GitHub / Awesome resource
  map, and paper-card collection. Treat Awesome repositories, benchmark lists,
  and code-list repositories as active discovery sources: search for high-star
  and actively maintained repositories, open the repository README / lists /
  linked projects, and extract missing papers, datasets, code links, and field
  groupings before finalizing the survey. Do not use those repositories as a
  substitute for official paper-source verification.
- Do not let an external skill's default artifact format override the user's semantic contract or selected platform. External APA reports, alternate Markdown readers, PRISMA reports, or local asset bundles can be kept as intermediate/source artifacts only when useful and should be clearly labeled.

## 何时用哪个 skill

| 用户意图 | Skill |
|----------|-------|
| 项目启动、自主科研、提出或实质调整方案、阶段取舍 | [科研三问与跨领域探索](references/research-principles.md) → [科学问题发现](../scientific-problem-discovery/SKILL.md) |
| 发现现象/失败案例，想分析原因、寻找问题或改进方法 | 本 skill 的 [`observation-to-problem`](references/observation-to-problem.md)，诊断与查证可交替，选定改进前完成核查 |
| 以 project 组织科研、补 Related Work / Reproduction / Dataset、交接与固定测评协议 | 本 skill 的 [`project-workflow`](references/project-workflow.md)，再按任务叠加下列 skill |
| 中文科研文档、Notion/Obsidian/飞书页面、wiki 笔记、中文技术说明的语言规范 | [`chinese-technical-writing`](../chinese-technical-writing/SKILL.md) plus the task-specific skill below |
| 选择、迁移或写入 Feishu / Notion / Obsidian | [`research-doc-workflow`](../research-doc-workflow/SKILL.md) + matching `*-doc-workflow` + the task-specific content skill |
| 任意 paper card / 论文卡片生成、补全、审核、同步 | [`paper-card-delivery`](../paper-card-delivery/SKILL.md) plus the task-specific skill below |
| 精读 PDF、MinerU、中英笔记、paper card | [`paper-deep-dive`](../paper-deep-dive/SKILL.md) |
| 领域综述、taxonomy、文献树、challenge-insight | [`survey-builder`](../survey-builder/SKILL.md) |
| 引用核验、claim-citation 对齐 | [`cite-verify`](../cite-verify/SKILL.md) |
| 实验复现包、artifact、config/commit 归档 | [`repro-pack`](../repro-pack/SKILL.md) |
| 本仓库训练/实验代码与记录 | [`research-dev-standards`](../research-dev-standards/SKILL.md) |

Paper-card gate: this router only summarizes the gate. The binding contract lives in [`paper-card-delivery`](../paper-card-delivery/SKILL.md). Do not duplicate or override its source-verification, metadata, image, caption, bullet-slot, sorting, or validator rules here.

Deep-dive gate: this router only selects and composes skills. The binding contract lives in [`paper-deep-dive`](../paper-deep-dive/SKILL.md). Do not duplicate or override its hierarchy, manuscript, mind-map, close-reading, formula, figure, reference, or completion rules here.

## 推荐主线（不要孤立使用）

```
目标 → 现象核验或理论前提 → 多视角重述 → 具体子领域 → 逐级上溯所属领域 → 近领域 → 跨领域 → 回本领域区分假设（推导、反例或最小实验）→ 跨轮复盘与取舍
```

baseline 复现为现象核验和诊断提供证据；Datasets 和 Evaluation 提供共同的数据/评价契约。Handoff 将本轮证据与下一步动作接回项目入口，足够成熟的发现再进入写作。

## 优先级（来自调研报告）

**立即吸收**：Paper RAG / local wiki、`survey-builder`、`cite-verify`、`repro-pack`、PaperSpine（有初稿时）

**中期**：Stats Sanity、LaTeX Writer、Nature-Skills

**按需**：Grant Writer、Academic Research Skills（流程较重，慎用）

## 与本仓库的衔接

- 实验与训练：按 `research-dev-standards` 在项目服务器预登记、验证并保留过程；正式报告由 `experiment-report-writing` 组织
- `repro-pack` 产物应能支撑实验记录中的「可复制命令 + 产物路径」
- Related Work、Reproduction 和 Datasets 都从项目入口可达；每次运行可追溯到论文/方法、代码版本、数据派生版本和评价协议版本。模板及职责见 [`project-workflow`](references/project-workflow.md)。
- 文档同步：统一通过 `research-doc-workflow` 按用户链接/说明选择 Feishu、Notion 或 Obsidian，并叠加对应适配器：`feishu-doc-workflow`、`notion-doc-workflow`、`obsidian-doc-workflow`

## 阶段门（大型任务前自检）

1. [关键节点三问](references/research-principles.md#关键节点的三问)中哪些已有证据、哪些未知？工程任务支撑哪个科学问题与长期目标？
2. 问题是否重要、可泛化、且下一步足够简单？ 是否分清任务固有限制与当前实现限制？另一种表述会如何改变检验？
3. 用户自己的判断、导师/论文/趋势/AI 的输入是否已经区分清楚？
4. 沿哪些上位问题逐级核查了通用解法，放回特殊约束后还剩什么困难，近领域提供了哪种不同看法，跨领域找到了什么原理或反例？经典方法的旧限制今天是否改变？迁移或不采用的依据是什么？ 若采用父领域方法，能否区分已有能力、直接迁移和针对性改造各自带来的变化？
5. 是否能画出从瓶颈、假设、设计到预期效果的因果链，而不只是复述模块？
6. 关键 Claim 的决定性证据是什么，实验是否排除了相关替代解释？
7. 作者声称、实验支持、我们的推断和尚未验证的内容是否已经分开？
8. Citation 是否真实支撑，结论是否越过证据边界？
9. 统计/指标是否自洽？指标衡量的量是不是这次要判断的现象？原始输出和失败样本与分数不一致时，去留是否按现象和指标并排决定，而不是只跟分数走？
10. 实验是否可复现（commit、config、command）？
11. 是否已经写下反事实预测：删除、替换或简化关键设计后应发生什么？
12. 哪个结果会改变认识或行动？下一项区分性检查是否比继续当前路线更有信息价值，何时应停止？ 若接续同一问题，累计证据改变了什么，还是只有工程状态变化？

## 详细调研摘要

见 [references/survey-report.md](references/survey-report.md)
