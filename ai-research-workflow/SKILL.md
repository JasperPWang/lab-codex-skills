---
name: ai-research-workflow
description: Orchestrates project-centered research, including observed-phenomenon diagnosis, research problem discovery, required related-work checks for method and experiment design, idea development and contribution checks against the closest prior work, baseline reproduction, datasets, evaluation, and experiment handoff. Use when a user observes a research failure/phenomenon and wants to understand or improve it, explores a research problem, designs a research method or experiment, organizes a project, or coordinates literature and experiments.
---

# AI Research Workflow

基于既有科研工作流调研报告组织的跨平台入口。历史源文档保留在飞书：
<FEISHU_OR_LARK_URL>

All durable document writes must also use [`research-doc-workflow`](../research-doc-workflow/SKILL.md) plus the matching platform adapter (`feishu-doc-workflow`, `notion-doc-workflow`, or `obsidian-doc-workflow`). The source of a workflow may be Feishu, but the destination is selected from Feishu, Notion, or Obsidian according to the user's current URL or explicit instruction.

## Observation Before Method Design

选题、恢复项目、重要实验复盘、发现异常或自主研究陷入调参时，主动使用 [scientific-problem-discovery](../scientific-problem-discovery/SKILL.md)，不等用户先指出问题。用自己的话区分用户的长期目标、当前最重要的未解问题和工程任务。阶段性复盘看实际能力与剩余差距；出现关键反证、目标偏移或准备转向时重新对齐，日常执行不反复打断。

For a specific phenomenon, failure case or desired improvement, use [observation-to-problem](references/observation-to-problem.md) for diagnosis. Verify the observation and distinguish competing causes. Reuse verified evidence within an unchanged diagnosis; on project resumption, new or materially revised questions or designs, or failed explanations, check recent primary sources online after reading the project record. Do not equate a list of titles, an uninspected repository or a generic citation with evidence.

If the cause remains uncertain, proceed with a diagnostic check/experiment that separates explanations. Do not substitute an architectural proposal or an improvement MVE for cause analysis and literature investigation. A short evidence-based diagnosis is sufficient; no full survey, paper translation, or repeated user approval is required. Explicit requests to defer investigation may be handled as provisional brainstorming, with assumptions and unresolved literature clearly identified rather than treated as established findings.

Treat cause analysis, related work, and diagnostic evidence as an iterative loop. Locating a failing module is not yet a mechanism explanation. Each recommended algorithm change must identify its hypothesis, evidence, predicted effect, and falsifier. Keep research priorities human-led; external autonomous-research systems are references, not an automatic stage machine or authorization to expand experiments.

## Related-Work Evidence for Design

When scouting research directions or evaluating a joint task, use [从任务交叉发现科学问题](../scientific-problem-discovery/references/mechanisms.md#方向三从任务交叉发现科学问题). Look for failures that separate task metrics miss. Check precedents for the joint setting as well as its parts before judging the contribution.

For consequential choices, use [evidence and decision checks](references/evidence-decisions.md) to identify what could reverse the decision, assess source independence and specify the smallest discriminating test.

For every research method proposal and experiment design, including ideas not prompted by a failure, apply the [related-work evidence requirements](references/observation-to-problem.md#2-核查相关工作方案设计前的必要步骤). In the design itself, identify the closely related papers and verified official repositories consulted, what each contributed, and any gaps remaining after targeted follow-up search. In the experiment card, put `参考依据与缺口` under `对照与基线` as specified by [`research-dev-standards`](../research-dev-standards/SKILL.md).

For a research idea or novelty question, use [先发展 Idea，再核查新增贡献](../scientific-problem-discovery/SKILL.md#先发展-idea再核查新增贡献) and its five-part answer order. Clarify the user's hypothesis before judging it. Before claiming novelty or recommending implementation, check project records and primary sources online as above. Reuse verified components and official implementations where appropriate. State exactly which claims the prior evidence covers; shared components alone do not settle the question.

**Cite related work in the conversation when proposing or revising a research method.** Put clickable links to the directly relevant papers and verified official repositories next to the design choices they informed. For a short reply, a compact `参考依据` block is fine if each source is explicitly mapped to a choice. Say what is borrowed or adapted and what is our own hypothesis. Include these citations in the chat even when the full design is saved elsewhere; a link to the design document alone does not suffice. If targeted follow-up search leaves a key choice without a verified source, state the gap in the chat and mark the choice as provisional where it depends on that evidence.

## Project-Centered Workflow

For a new project, an existing project's organization, baseline reproduction, or dataset intake, read [`references/project-workflow.md`](references/project-workflow.md). It owns the project-level relationship between Related Work, Reproduction, Datasets, Ideas, Evaluation, Experiments, and Handoff. Use the linked templates as starting points and fill only evidence-backed fields.

At project kickoff, create `related_work/README.md` in the research project root and link it from the project entry. If an equivalent directory exists, use its index (add a README there only if it lacks an index). All repositories for the same research project share that one index. Whenever a paper informs method design, baseline selection, or evaluation, update its entry in the same task with the specific decision it informed.

Keep the project as the main entry. Map existing pages/files first; add missing responsibilities without moving or duplicating established records. Experiment reports remain under `experiment-report-writing` (Notion by default), source-data protection under `research-dev-standards`, paper cards under `paper-card-delivery`, and full surveys under `survey-builder`. A compact project-related-work matrix does not require a full survey or a full deep dive for every paper.

The project's task-organized Notion Related Work page can seed the local index; it is not a prerequisite or a mirror. Keep verified local additions even if Notion lags. Use the project's separate Notion `Integrations` document for question-driven discussions across tasks, not as a second paper inventory. See [Notion 与本地索引](references/project-workflow.md#notion-与本地索引).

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
7. Baseline pressure: tune baselines, run ablations, and compare against the simplest strong alternative before claiming novelty.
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
| 发现现象/失败案例，想分析原因、寻找问题或改进方法 | 本 skill 的 [`observation-to-problem`](references/observation-to-problem.md)，完成相关工作核查后再衔接诊断/改进实验 |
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
观察/问题线索 → 现象核验 → [原因假设 ↔ Related Work ↔ 诊断证据] → 改进假设/MVE → 固定协议实验 → 判断更新
```

baseline 复现为现象核验和诊断提供证据；Datasets 和 Evaluation 提供共同的数据/评价契约。Handoff 将本轮证据与下一步动作接回项目入口，足够成熟的发现再进入写作。

## 优先级（来自调研报告）

**立即吸收**：Paper RAG / local wiki、`survey-builder`、`cite-verify`、`repro-pack`、PaperSpine（有初稿时）

**中期**：Stats Sanity、LaTeX Writer、Nature-Skills

**按需**：Grant Writer、Academic Research Skills（流程较重，慎用）

## 与本仓库的衔接

- 实验与训练：始终叠加 `research-dev-standards`（Notion 实验记录、`RoadMap.md`、小步验证）与 `experiment-report-writing`
- `repro-pack` 产物应能支撑 Notion 实验页中的「可复制命令 + 产物路径」
- Related Work、Reproduction 和 Datasets 都从项目入口可达；每次运行可追溯到论文/方法、代码版本、数据派生版本和评价协议版本。模板及职责见 [`project-workflow`](references/project-workflow.md)。
- 文档同步：统一通过 `research-doc-workflow` 按用户链接/说明选择 Feishu、Notion 或 Obsidian，并叠加对应适配器：`feishu-doc-workflow`、`notion-doc-workflow`、`obsidian-doc-workflow`

## 阶段门（大型任务前自检）

1. Research question 是否明确？
2. 问题是否重要、可泛化、且下一步足够简单？
3. 用户自己的判断、导师/论文/趋势/AI 的输入是否已经区分清楚？
4. Literature / source list 是否足够，且是否读到原文、附录、限制而不只读摘要？方案是否先用了项目已有资料和可信网上来源，并在已有工作上只多走一步？
5. 是否能画出从瓶颈、假设、设计到预期效果的因果链，而不只是复述模块？
6. 关键 Claim 的决定性证据是什么，实验是否排除了相关替代解释？
7. 作者声称、实验支持、我们的推断和尚未验证的内容是否已经分开？
8. Citation 是否真实支撑，结论是否越过证据边界？
9. 统计/指标是否自洽？指标衡量的量是不是这次要判断的现象？原始输出和失败样本与分数不一致时，去留是否按现象和指标并排决定，而不是只跟分数走？
10. 实验是否可复现（commit、config、command）？
11. 是否已经写下反事实预测：删除、替换或简化关键设计后应发生什么？
12. 是否说明假设在何种数据、场景或监督变化下失效，以及下一个区分性实验是什么？

## 详细调研摘要

见 [references/survey-report.md](references/survey-report.md)
