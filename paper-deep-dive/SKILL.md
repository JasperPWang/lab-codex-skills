---
name: paper-deep-dive
description: Canonical single-paper deep-dive delivery standard, with Notion as the durable target. Use whenever the user mentions deep dive, 深读, 详细解析, detailed-read, dive into a paper, full paper reading, 原文中译稿, or asks to audit/repair a deep-dive package. Produces one self-contained Notion main page whose body is only the complete 原文中译稿. Do not add a 精读稿, 精读部分, Paper Card, 论文解析树, close reading, or mechanism synthesis unless the user explicitly requests that artifact in the current task. English-manuscript and close-reading pages are optional only when explicitly requested.
---

# Paper Deep Dive

Short description: PDF to deep paper notes workflow. Historical source: Feishu wiki AI Research Skills; current durable delivery is Notion-first.

Use this skill when the user wants a complete paper reading workflow from PDF to stable notes, paper card, assets, and shareable summaries.

## Single Source of Truth

This skill is the only canonical delivery standard for single-paper deep dives. Other skills may trigger, route, write to Feishu/Notion/Obsidian, preserve Chinese wording, or distill the finished deep dive into a wiki, but they must not define a second deep-dive structure or mark a package complete under weaker rules.

When any user request says `deep dive`, `深读`, `详细解析`, `detailed-read`, `dive into`, `精读这篇论文`, or requests a complete `原文中译稿`, treat it as this full workflow unless the user explicitly asks for a lighter artifact such as quick summary, paper card only, partial translation, or English manuscript only. A lighter artifact must be labeled as such and must not be called a compliant deep dive.

The completion standard is product-level, not effort-level. A good summary or a partial translation is still incomplete. A package is compliant when the main page contains the complete Chinese manuscript, and figures/captions, formulas, references, hierarchy, and target-platform read-back verification all pass the delivery gate below. A `精读稿` is not part of the default package. Do not add a main-page `精读稿` / `精读部分`, Paper Card, editable `论文解析树`, source-order close reading, or mechanism synthesis unless the user explicitly requests that artifact in the current task. Child pages are not part of the default completion gate. Missing a `精读稿` is never a completion failure.

## Canonical Platform Delivery Gate

For repairs of existing pdf2zh/imported Chinese manuscripts, follow the user's [local-first execution policy](../paper-pdf2zh-notion-import/references/local-first-repair.md): deterministic scripts and the verified local model handle bulk work (prefer A800; if its free VRAM is insufficient, try the user's 3090 Qwen service); the hosted conversation receives compact audits and only unresolved evidence. Do not turn a full manuscript repair into a hosted-model rewrite by default. All source-fidelity and completion gates below still apply.

Also use [`research-doc-workflow`](../research-doc-workflow/SKILL.md) and [`notion-doc-workflow`](../notion-doc-workflow/SKILL.md) for new deep dives. Notion is the canonical durable target because Feishu storage is limited. Keep one Markdown-first manuscript and close-reading structure; only Notion hierarchy, native equations/captions, uploads, editable trees, citation chrome, and write verification need platform adaptation. Do not create or maintain a parallel Feishu deep-dive copy unless the user explicitly requests a legacy repair or migration.

## Canonical Paper Card Gate

When this workflow creates or modifies a paper card, also use [`paper-card-delivery`](../paper-card-delivery/SKILL.md). That skill is the canonical standard for official-source verification, fixed card format, figure/caption selection, and structural validation. Do not finalize the card from this deep-dive skill alone.

## Canonical Chinese Technical Writing Gate

For `原文中译稿`, `完整中文译稿`, Chinese figure captions, Chinese table captions/notes, and any explicitly requested `精读稿` or Chinese paper-card prose, also use [`chinese-technical-writing`](../chinese-technical-writing/SKILL.md). Preserve official English source text in `英文原文稿`, formulas, named architectures/models/methods such as `Transformer` and `DINO`, dataset names, symbols, and table cell content. Translate generic technical concepts into Chinese, but do not translate official names or force them into awkward Chinese names.

## Borrowed Method Layer

This is the user's canonical deep-dive workflow. It may borrow useful reading methods from downloaded skills, but those skills do not own the final package semantics or target-platform representation.

- From `nature-reader`, borrow the source-map-first method: build stable source
  block IDs such as `S001`, `F001`, `T001`, preserve original / Chinese
  correspondence, keep figure/table captions attached to the relevant text, and
  record uncertainty instead of guessing.
- Do not publish the external `nature-reader` artifact contract as-is. A lone `paper.md`, `source_map.json`, `translation_notes.md`, or bilingual reader does not replace the required self-contained main page. These files may be intermediate material or part of an explicitly requested Obsidian package.
- Use the source map as an internal scaffold for the main-page `原文中译稿`; use it for an `英文原文稿` or a `精读稿` only when the user explicitly requests that optional artifact. The final deliverable must use the selected platform's native images/captions, formulas, hierarchy, and read-back verification through `research-doc-workflow`.
- Do not publish the source map, bilingual snippets, or block IDs on the default manuscript page. If the user explicitly requests a `精读稿`, short bilingual source snippets or block IDs may appear there when they clarify a key claim, equation, or figure. That section remains analytical material rather than a second translation.

## Mechanism Interrogation Gate

Treat deep reading as reconstruction followed by audit. First recover the strongest version of the authors' logic; only then test whether the problem is important, the assumptions are defensible, the design addresses the stated bottleneck, the evidence excludes relevant alternatives, and the conclusion stays within the evidence boundary. Do not confuse skepticism with automatic rejection.

This mechanism audit is an internal reading check. Do not write it into the default page. Publish it only inside a `精读稿` that the user explicitly requested in the current task. Before calling such an explicitly requested close reading complete, establish all of the following from the source package:

- the concrete prior-method bottleneck and its proposed causal explanation;
- the key assumptions and the falsifiable predictions they imply;
- a design-to-mechanism chain: `design -> changed information/constraint/optimization -> predicted effect`;
- the decisive experiment, control, or ablation for each central mechanism claim;
- plausible alternative explanations that the experiments do or do not rule out;
- counterfactual predictions for removing, replacing, or simplifying a module;
- the data, scene, supervision, or optimization conditions under which the method should fail;
- the smallest credible alternative design and the next question that would discriminate between explanations.

Keep `作者声称`, `实验支持`, `我们的推断`, and `尚未验证` distinguishable in analytical notes. These are evidence statuses, not mandatory repeated headings. Do not inject this analysis into the source-faithful `原文中译稿`. If a `精读稿` was explicitly requested, put the analysis only in that separated section.

## When To Use

- Reading a new paper deeply rather than only summarizing it.
- Converting the verified paper source into one self-contained main page whose body is the complete faithful Chinese translation. Do not append a 精读稿.
- Preparing Notion paper pages/notes, or repairing an existing legacy page in another platform when explicitly requested.
- Auditing whether figures, claims, assets, and citations are complete.

If the user says `deep dive`, `深读`, `详细解析`, `dive into`, or asks to deeply read a single paper, use this full workflow by default. Do not downgrade it to a quick summary, paper card only, or close-reading note only unless the user explicitly asks for a lighter output.

## Non-Negotiable Deliverable

For papers with an accessible official PDF or full-paper HTML, the sole mandatory durable artifact is the Notion main page. Its body is the complete faithful `原文中译稿` in source order, and it stops there. Do not append a section titled `精读稿` or `精读部分`. Do not add a Paper Card, editable `论文解析树`, source-order close reading, or mechanism synthesis to that page.

`<paper short name>｜英文原文稿` and `<paper short name>｜精读稿` are optional artifacts. Do not create either by default, and do not embed a `精读稿` in the main page by default. Create a `精读稿` only when the user explicitly requests it in the current task, or when repairing a page whose existing `精读稿` the user asked to keep. Absence of a `精读稿` is never a completion failure. An existing `精读稿` on a page under manuscript repair stays untouched unless the user asks to remove or revise it; do not treat that repair as a request to add or expand one.

If the PDF can be downloaded or viewed, use pdf2zh to produce the Chinese draft, then repair it against official arXiv HTML or LaTeX and visually verify against the PDF. Reuse an existing translated/imported draft when repairing or migrating; do not require a fresh conversion. MinerU is only a fallback when neither usable HTML nor LaTeX can be found for the material in question. Do not use context length, page length, one-turn time, target-page size, translation workload, or "current tool path" as reasons to downgrade it into a section summary, structured outline, selected excerpts, or partial translation. Chunk the paper by sections, append incrementally, and continue until the main page is complete.

Only three conditions justify not producing the complete main-page Chinese manuscript: the full paper source is inaccessible, reproduction is blocked by a clear licensing/copyright constraint, or the user explicitly asks for a lighter / partial artifact. Otherwise, an incomplete `原文中译稿` is work in progress, not a compliant deep dive.

## Source Acquisition Priority

Before conversion or writing any target page/note, identify the complete source package and locate usable official HTML or LaTeX. Search for arXiv HTML (`https://arxiv.org/html/<id>` and versioned variants) and arXiv LaTeX source, publisher/proceedings HTML, OpenReview/forum HTML, CVF/open-access HTML, and project-page paper HTML when present. HTML/LaTeX is not optional source decoration: it supplies section hierarchy, paragraph boundaries, formulas, figure/table nodes, captions, references, and supplementary links. The default production sequence is pdf2zh draft → HTML/LaTeX-grounded repair → PDF visual checks and target read-back, not MinerU extraction → translation.

For papers that have an arXiv version, search and inspect the arXiv landing page, arXiv PDF, arXiv HTML, and LaTeX source before using a conference or publisher PDF as the main extraction source. Prefer arXiv HTML / LaTeX for structure, formulas, captions, references, and appendix discovery; prefer arXiv PDF for page layout, figure placement, and visual cross-checking. The reason is practical: many official conference PDFs omit appendices or supplementary sections, while arXiv often preserves the fuller manuscript.

Use venue/publisher pages and their official article/proceedings HTML for official metadata, acceptance venue, project/code links, supplement links, and cross-checking, but do not assume the venue PDF is the complete manuscript. If the only PDF initially found is from CVF, ACM, IEEE, Springer, PMLR, OpenReview, NeurIPS, a conference proceedings site, or a publisher landing page, explicitly search for separate `supplementary`, `appendix`, `supp`, `supplemental material`, `additional material`, `SM`, or `PDF supplementary` files on the same page, the official HTML page, the proceedings page, OpenReview, the project page, author/lab page, and arXiv.

When HTML and PDF disagree, treat official HTML / LaTeX as the first authority for source text, section order, formulas, captions, and references when it clearly preserves the paper source; cross-check figure placement, page layout, missing appendices, and visual assets against the PDF and supplement. Record meaningful discrepancies instead of silently choosing one source.

If a separate appendix/supplementary PDF exists, it is part of the deep-dive source package unless the user explicitly excludes it. Download it alongside the main PDF, include its sections, figures, tables, formulas, captions, algorithms, and references in the source map, and reflect it in the main-page `原文中译稿`. If an optional English manuscript is explicitly requested, include the same source coverage there. A deep dive based only on a conference main PDF is incomplete when a separate supplement exists and has not been inspected.

**Supplementary / appendix priority:** use pdf2zh (or an existing translated draft), then repair against usable HTML or LaTeX covering that supplement. Missing HTML alone does not justify MinerU: check whether the arXiv LaTeX package contains the appendix/supplement first. Only when both usable HTML and LaTeX are unavailable for that material may MinerU via `.tools/mineru-md.sh` provide a fallback extraction scaffold; verify it against the official PDF. Record the fallback per component, so a PDF-only supplement does not trigger MinerU for a main paper with usable HTML/LaTeX. PyMuPDF and similar tools remain suitable for narrow visual checks or a documented fallback if MinerU fails.

Record the source package in task notes and compact source metadata: arXiv ID/version when available, arXiv PDF status, arXiv HTML URL/status, LaTeX source status, publisher/proceedings/OpenReview/CVF HTML URL/status, venue/publisher PDF status, supplementary/appendix PDF status, project/code links, and extraction date. If no HTML version is found, state the searched routes briefly; do not write `HTML not checked`. If no supplement is found, state the searched routes briefly; do not write `supplement not checked`.

## Workflow

### Imported PDF Translation Repair Path

When the user provides an arXiv PDF or paper title and asks to download, run
`pdf2zh`, and import the Chinese PDF into Notion, also use
[`paper-pdf2zh-notion-import`](../paper-pdf2zh-notion-import/SKILL.md). That
skill owns the direct Notion desktop import, title-based PDF renaming, local
artifact cleanup, and the mandatory two-round
repair/read-back cycle. The imported PDF is always draft material; a successful
Notion upload is not a completed `原文中译稿`.

When the user has already translated a paper PDF with `pdf2zh-next` and manually imported the resulting PDF into Notion or Feishu, treat the imported page as a **draft translation**, not as a completed `原文中译稿`. This path is an accepted entry point and does not require re-running PDF translation, but it must pass the same source-fidelity and platform verification gates before delivery.

For an existing Notion manuscript, follow the [default repair scope and stopping rule](../paper-pdf2zh-notion-import/SKILL.md#default-repair-scope-and-stopping-rule): continue across batches and rounds without a user reminder until the requested scope passes or no safe work remains.

**One-line workflow trigger:** `帮我 pdf2zh 并导入 Notion` is sufficient to invoke the full import workflow. Do not ask the user to restate the repair rules. Resolve the latest arXiv PDF and run conversion through [`paper-pdf2zh-notion-import`](../paper-pdf2zh-notion-import/SKILL.md): collect/review terms, use an engine-compatible glossary path, preserve English figure interiors and table cells, and audit/correct terminology in the actual newly generated PDF before verified import. Then import directly into the supplied Notion parent and perform the two-round repair/read-back cycle below. Graphic-line protection thresholds do not disable figure-text translation.

**Imported-page delivery rule:** The existing imported Chinese page is the primary deliverable, and that deliverable is the Chinese manuscript only. Do **not** create `英文原文稿`, a main-page `精读稿` / `精读部分`, a Paper Card, an editable `论文解析树`, close-reading notes, or a standalone `精读稿` child page unless the user explicitly asks for that artifact in the current task. Verify the Chinese manuscript against the latest official PDF and available HTML/LaTeX, repair source-order structure, formulas, figures and native captions, tables, appendices, references, and body citations, then perform target-platform read-back verification. A missing `精读稿` is correct, not incomplete.

- **A. Identify the source.** Locate the imported page and source PDF. Preserve imported figures, tables, and page order as draft material, then compare them against the source PDF and, when available, official HTML / LaTeX.
- **B. Fix identity and navigation.** Rename the page property to the verified Chinese paper title only. Keep the official English title in the opening block as an ordinary paragraph, not a heading. Do not place a Chinese title under the English title; the page property already carries the Chinese title. Add the latest arXiv PDF, Project Page, and Code links above the abstract when available. Do not add `英文原文稿` or `精读稿` links or sections unless explicitly requested; never infer URLs from a filename.
- **C. Repair structure.** Restore heading levels from the paper's numbered hierarchy, reconnect PDF-split paragraphs, remove duplicate headers/footers and conversion artifacts, and anchor figures/tables to the passages that explain them.
- **Run-in headings.** When a short opening phrase labels a category or distinguishes parallel paragraphs (as in a LaTeX run-in heading), keep it in the paragraph and bold only the label and its closing punctuation. In Notion use native rich-text bold, not literal asterisks or a new heading block. Do not infer a label just because the first sentence is short. On read-back, check that the explanation, equations, and citation links retain their original formatting.
- **Reader-edition back matter.** Unless requested otherwise, omit standalone acknowledgments and author/contributor biographies (including their portraits and personal-homepage links) from the Chinese reading copy. Preserve the original source, byline, contribution statements, technical appendices and references. Identify the section boundaries before removing blocks; do not drop everything after the conclusion or remove technical material merely because it appears near a biography.
- **C1. Normalize numbered headings at every depth.** Use the numeric prefix to determine hierarchy, not the importer’s visual level: a one-part prefix such as `N.` (`3.`, `4.`) is a top-level section; a two-part prefix such as `N.M.` (`3.1.`, `4.2.`) is its subsection; a three-part prefix such as `N.M.K.` (`3.1.1.`, `4.2.1.`) is its sub-subsection; continue the same rule for deeper prefixes. Normalize full-width heading punctuation `．` (U+FF0E) to the ASCII period `.` before parsing, so `4．2．方法` becomes `4.2. 方法`. In ordinary structural text, normalize full-width slash `／` (U+FF0F) to `/`, full-width hyphen-minus `－` (U+FF0D) to `-`, and full-width brackets `［］` (U+FF3B/U+FF3D) to `[]` when they are citation, list, or link delimiters. Protect LaTeX, code, URLs, file paths, and existing backslash-escaped sequences before this cleanup, then restore them exactly; never perform a blind global replacement. Do not replace unrelated Chinese punctuation in ordinary prose. Default to `## 3. Section title`, `### 3.1. Subsection title`, and `#### 3.1.1. Sub-subsection title`. If the source consistently omits punctuation (`3 Title`, `3.1 Subtitle`), preserve that style for the whole manuscript; never mix punctuated and unpunctuated forms or place a deeper numeric prefix above its parent.
- **D. Repair formulas.** Restore inline formulas as native inline equations or exact `$...$` LaTeX, restore display equations and numbering, and sample early, middle, formula-heavy, and appendix sections.
- **E. Repair figures and tables.** Convert figure captions to native caption fields and keep the complete translated source caption without a duplicate paragraph or agent-written summary. Preserve English table cells and translate only table titles/notes. For PDF2zh imports into Notion, follow the [table image rule](../paper-pdf2zh-notion-import/SKILL.md#table-images-in-the-imported-manuscript): reuse a verified screenshot or crop the original PDF, even for simple tables.
- **E0. Caption parser check.** Before writing a native Notion/Feishu image caption, verify that escaped citation delimiters such as `\[33\]` will not be parsed as block syntax. If the caption parser cannot preserve them, convert only those citation markers inside the caption to ordinary visible parentheses while keeping body citations and reference numbering unchanged; then verify that the caption is stored on the image block and no duplicate caption paragraph remains.
- **E1. Repair imported table corruption.** Inspect each table and its neighboring blocks for broken rows, repeated cells, OCR residue, or captions fused to data. On the Notion PDF2zh path, verify the source-PDF image and its Chinese caption before removing confirmed import debris; do not rebuild even a simple table unless the user explicitly requests an editable version. For other import paths, keep a reliable editable table and use an official PDF/HTML screenshot when extraction is unreliable.
- **E2. Author contacts and resource links.** Author email addresses must be written as ordinary visible text, not intentionally wrapped in Markdown links, `mailto:` links, or code formatting. Notion may auto-link a bare email during rendering; do not add an explicit link or change its visible text to code merely to fight that platform behavior. **Only in the opening resource block of a deep-dive Chinese manuscript**, put the verified paper PDF, project, and code links in that order, one per paragraph. Each paragraph contains only the clickable full URL: no `来源` heading and no prefix such as `PDF:`, `Project Page:`, or `Code:`. On read-back, the entire visible paragraph must equal its link destination. This rule does not change body citations, bibliography entries, English manuscripts, paper cards, or general research documents.
- **F. Repair citations.** A Chinese-manuscript reference **title may be translated**, but authors, venue, publisher, year, volume/issue, pages, DOI/arXiv identifiers, URLs, and other bibliographic metadata remain in the source language. Keep `[n]` labels, one reference per paragraph, and restore verified PDF URLs. Body citation links must use the same URL map.
- **G. Verify completion.** Run the full main-page completion gate and record unresolved figure, table, formula, reference, URL, or hierarchy issues. A manually imported page is complete only after repair and fetch/read-back verification. Absence of a `精读稿`, Paper Card, or editable tree is not a failure. Presence of a newly added `精读稿` that the user did not request is a failure.

**Two-round repair is mandatory for imported pages.** Round 1 fixes structure and source fidelity against HTML/LaTeX/PDF. Round 2 starts from a fresh Notion read-back and independently audits formulas, inline math, figure/caption placement, table integrity, references, body citation links, appendices, and conversion residue. A first-pass upload or a single visual scan is never a completed delivery.

1. Capture source metadata and source package inventory: title, authors, year, venue, DOI/arXiv, arXiv PDF URL/status, arXiv HTML URL/status, LaTeX source status, publisher/proceedings/OpenReview/CVF HTML URL/status, venue/publisher PDF URL, supplementary/appendix PDF URL(s), project/code links, local source paths, and extraction date.
2. Generate the Chinese draft with local pdf2zh/pdf2zh-next, using the translation settings in [`paper-pdf2zh-notion-import`](../paper-pdf2zh-notion-import/SKILL.md): preserve English figure interiors and table cells. For repair/migration, reuse the existing translated/imported draft instead of rerunning conversion. Parse official HTML or LaTeX into an inspectable source scaffold; preserve figure references and equation context. Apply this priority separately to the main paper and supplements. Do not run MinerU when usable HTML or LaTeX covers the material.
3. Repair the pdf2zh/imported draft against official arXiv HTML or LaTeX (best official HTML/LaTeX for non-arXiv papers). This reconciliation is mandatory, not optional. Repair translation accuracy, section order, natural paragraph boundaries, formulas, figures, tables, captions, appendices, body citations, and references. Use the official PDF for visual fidelity and completeness. If neither usable HTML nor LaTeX can be found, record the searches, use MinerU only as a fallback scaffold, and reconcile against the official PDF before publishing.
4. Build a source map inspired by `nature-reader`: stable block IDs for body text, figures, tables, captions, equations, appendices, and references; page / section location; extraction confidence; and links between first figure/table mention and the visual asset.
5. Build a verified English source scaffold internally from official HTML/LaTeX/PDF. It must be complete enough to support paragraph-level translation and audit, but it is a working artifact, not a required reader-facing page. If the user explicitly requests `<paper short name>｜英文原文稿`, publish the complete original English text in source order and verify it independently.
6. **English source correction gate (mandatory before final Chinese repair/delivery, not before running pdf2zh):** re-open the official arXiv HTML or LaTeX and verify the internal English scaffold. Check section order, paragraph continuity, formulas, figure/table captions, appendix/supplement coverage, body citations, and References. Use the PDF for layout/visual cross-check. For non-arXiv papers, use the best official HTML/LaTeX. For any paper or supplement where neither is usable, record the searches and visually verify its fallback scaffold against the official PDF. This gate applies even when no English child page is published.
7. Repair the pdf2zh or existing Chinese draft into the complete faithful main-page manuscript using the corrected source scaffold. It must preserve section hierarchy, paragraph correspondence, formulas, figure/table positions, citations, captions, references, appendices/supplements, and layout structure as much as the target editor allows. Correct translation of the paper body, figure captions, table captions/notes (表注), appendix/supplement prose, and explanatory text into Chinese, but keep table cell content in the original English and keep References / bibliography entries source-faithful with the `[n] … . URL [url](url)` PDF-link contract. A partial translation is allowed only as a clearly marked WIP state.
8. **Chinese terminology correction gate (mandatory after the Chinese manuscript draft exists):** do a dedicated second pass over `原文中译稿` for terminology only. Reuse the reviewed glossary and decisions from the [PDF2ZH terminology workflow](../paper-pdf2zh-notion-import/references/terminology-workflow.md) when available; otherwise collect and review the relevant terms from official sources. Verify key method/model/dataset/loss/module terms are consistent; keep named architectures, models, methods, datasets, and official components such as `Transformer` and `DINO` in their official English form; add a Chinese gloss only when it improves comprehension; and translate generic technical concepts instead of leaving avoidable English phrase islands. Fix inconsistent renderings of the same term across sections. This gate concerns faithful translation of the source paper, not applying a new Chinese-manuscript writing template. The manuscript terminology gate and the PDF audit are separate: passing either does not certify the other. Do not mark the Chinese manuscript complete until this terminology pass is done.
8b. **Reference / citation verification gate (mandatory for the main manuscript):** build a single `[n] → PDF URL` map (prefer arXiv PDF), apply it to References (`. URL [url](url)`) and body (`[[n](url)]`), then verify URL correctness and cross-consistency as specified in Reference and Citation Link Contract. If an optional English manuscript is published, apply and verify the same map there. For an imported PDF2ZH Chinese manuscript, the cited paper title may be translated, but all other bibliographic fields must remain source-faithful.
9. Create or update the main reader-facing page. Its body is the complete `原文中译稿` and nothing after it. The opening must follow a paper-like title block before the abstract: official English title as an ordinary paragraph, original English author list and affiliations, then separate verified links for the latest arXiv PDF, Project Page, and Code. Do not place a Chinese title under the English title. Continue with the source-faithful abstract and manuscript in normal paper order, through references and any included appendices. Stop there. Do not append `精读稿`, `精读部分`, a Paper Card, `论文解析树`, close reading, or mechanism synthesis. Do not create or link child artifacts unless explicitly requested.
10. A `精读稿` is out of scope unless the user explicitly requests it in the current task. When they do, keep it clearly separated from the source-faithful `原文中译稿`, either as a later section on the same page or as `<paper short name>｜精读稿`. Inside that requested artifact only: create the Paper Card first, then the editable `论文解析树`, then a source-order analytical close reading and integrated mechanism synthesis. The tree follows problem -> concrete bottleneck -> key assumption -> design/mechanism -> changed information or constraint -> predicted effect -> decisive evidence -> boundary, and keeps information flow distinguishable from the causal chain. Follow the paper's own section order. Do not insert a repeated per-section heading or paragraph such as "what this means for my world-model research" / "对你的 world model 研究意味着什么". Put user-specific implications only in the final synthesis. Use `###` or lower-impact paragraph/list structure for close-reading subsections. Do not use `####` headings for those subsections because `####` is reserved for paper-card titles. Validate that Paper Card with [`paper-card-delivery`](../paper-card-delivery/SKILL.md).
11. Store figures and assets in a stable assets folder.

Paper-card content standards live in [`paper-card-delivery`](../paper-card-delivery/SKILL.md). This deep-dive skill must not duplicate or override paper-card source verification, metadata, image/caption selection, fixed bullet slots, sorting, or structural validation.

## Local MinerU Fallback (HTML and LaTeX unavailable only)

MinerU is not a default step or a prerequisite for pdf2zh, migration, or deep-dive completion. Invoke it only after searches establish that neither usable official HTML nor LaTeX covers the material being repaired. It supplies an extraction scaffold, not a replacement for pdf2zh translation or official-PDF verification. If either HTML or LaTeX is usable, skip MinerU; its missing local runtime is then irrelevant to completion.

- Preferred wrapper in this vault: `$WORLD_MODEL_VAULT/.tools/mineru-md.sh`
- MinerU binary on this machine: `$WORLD_MODEL_VAULT_MINERU_BIN`
- Check current wrapper/binary availability only when the fallback is needed; do not assume a historical installed version is still available.
- Store conversion PDFs and pdf2zh outputs in `/Users/wangpu/Downloads/<task-slug>/` as specified by `paper-pdf2zh-notion-import`; task-local fallback extraction, source snapshots, and temporary figure assets may use `.tools/tmp/codex/<task-slug>/`. Clean task-created artifacts only after successful delivery verification, respecting requested retention and recoverable cleanup.
- MinerU is a conversion draft, not the authoritative final text. Record why both HTML and LaTeX could not be used and verify the scaffold against the official PDF: section order, paragraph continuity, equations, figures, captions, tables, appendices, citations, and references. If usable HTML/LaTeX becomes available later, repair against it instead.
- If MinerU misses or corrupts formulas, figures, captions, appendices, or references, repair from official HTML/LaTeX/PDF or the official publisher source before marking the deep dive complete.
- If MinerU itself fails but the PDF is accessible, try the local wrapper again with a clean output directory, inspect the error, and then use a structured fallback such as official HTML/LaTeX, publisher HTML, Docling, Marker, PyMuPDF, or pdfplumber. MinerU failure is a workflow problem to resolve or work around, not permission to ship manuscript summaries.

## Manuscript Fidelity Requirements

- The main-page `原文中译稿` must preserve paper-like citation flow. Preserve the source paper's citation style in the body: author-year forms such as `（Hassan 等人，2019a）` are valid and should not be forcibly converted to numeric citations. When a verified PDF URL exists, the citation text should carry the link. Numeric citations must remain bracketed when the source uses them, with the numeric PDF-link contract below applied.
- The main-page manuscript must cover the full source package: Abstract, Introduction, all numbered/named main sections, Conclusion/Discussion, **appendices and/or supplementary materials when they exist**, figure and table captions, algorithms, and References. If an optional English manuscript is requested, it must cover the same source package. Record any user-requested exclusions.
- **Supplementary / appendix is first-class deep-dive content**, not an optional add-on. Include it in the main-page Chinese manuscript; include it in an optional English manuscript when one is requested. A package that stops at the main conference PDF while a usable supplement exists is incomplete.
- Before marking complete, compare the main-page manuscript against the official source section list including appendix/supplement headings. Apply the same check to any optional English manuscript that is published.
- **Figure and table placement in a reflowed manuscript:** Identify each visual by its source number and caption, then locate the passage that first explains or interprets it using the official HTML/LaTeX (or explicit references in the PDF if structured source is unavailable). Normally place it just after that complete paragraph in the same subsection. An incidental forward reference is not the anchor: keep an appendix table in its appendix and an intentional opening teaser at the opening. Printed floats and import order are layout evidence, not mandatory reading order. If a float cuts a paragraph or separates an equation from its introduction, restore the text first. Move the visual with its caption and notes; preserve numbering, grouped panels and user-provided table screenshots. Leave an already well-placed visual alone. Use native Feishu/Notion image blocks or stable relative Obsidian assets when reliable official image assets are available.
- **Figure framing gate.** For each imported or replacement figure, compare the actual asset side by side with the corresponding figure in the same-version rendered PDF. Match by caption and panel content, not number alone. Check the occupied area within the canvas, panel count/order, labels, and all four edges. An official URL, HTTP 200, correct aspect ratio, or matching caption does not prove the framing is correct. LaTeX `trim`, `clip`, `viewport`, subfigure assembly, and HTML/CSS cropping are reasons not to reuse the raw image without this check. Keep a matching asset; otherwise reproduce the printed composition or crop the full figure from the PDF at legible resolution, excluding surrounding prose and the separately attached caption. Do not auto-trim intentional whitespace. After writing, reopen the delivered image and check it against the approved crop (identical downloaded bytes suffice if no display crop is applied). Record the source page/figure and pass or discrepancy in the local audit. An unresolved mismatch is not a pass.
- For tables, check headers, numbers, merged cells, symbols, emphasis, and footnotes against the official rendering. MinerU is a locator, not the visual authority.
- Attach captions using the selected platform's native or established representation: native image captions in Feishu/Notion, and the vault convention or meaningful alt text in Obsidian. Captions with formulas may use an immediately adjacent formula-capable block when the native caption cannot preserve TeX; preserve the exact TeX source and do not duplicate the caption.
- Figure captions are source-fidelity content. The main-page Chinese manuscript must use a complete Chinese translation of each caption. An optional English manuscript must preserve the official original caption. Do not replace captions with agent-written summaries or source-process notes.
- Table translation rule for `原文中译稿`: translate table captions and table notes into Chinese; do **not** translate table cell content, including headers and body cells. An optional English manuscript keeps both captions and cells in the original English.
- For a Notion manuscript imported via PDF2zh, the original-PDF table image with its Chinese caption is the default deliverable, not a fallback. For other delivery paths, retain a reliable editable table where supported; when layout is unreliable, include an official PDF crop or verified official HTML screenshot as the visual authority, with the translated title/notes attached once. Record an image-only fallback for those other paths if an editable rendering is unreliable.
- Formulas must be checked against official HTML/LaTeX/PDF and preserved in LaTeX where possible. This includes inline formulas, not only displayed equations. Do not publish pages where important equations, inline variables, losses, or symbolic expressions have collapsed into prose or lost subscripts/superscripts.
- The complete Chinese manuscript follows a verified source map (official HTML/LaTeX or, per component, the documented and visually verified official PDF fallback) in original section order, one natural paragraph at a time, including figure/table positions, formula placement, body citations, References, captions, appendices/supplements, and table structure. For `pdf2zh` imports, reconstruct paragraph boundaries from that source map: merge page/column fragments, split falsely fused paragraphs, remove duplicated overlap, and correct reordered columns. Chinese punctuation, paragraph length, PDF text extraction, and current platform block boundaries are anomaly detectors only, never the final authority when official HTML/LaTeX exists. Its References section remains the source-faithful bibliography with the same `[n]` labels and PDF-link contract derived from the source map.
- Chinese terminology must be deliberate. Translate generic technical concepts into accurate Chinese, but keep named architectures, models, methods, datasets, and official components unchanged in their source form, including names such as `Transformer` and `DINO`. Add a short Chinese gloss on first use only when it helps comprehension; do not invent translations for official names. Do not leave dense generic English terminology untranslated in ordinary Chinese explanatory prose. After drafting the Chinese manuscript, run the dedicated terminology correction gate before marking it complete.

## Reference and Citation Link Contract (mandatory)

This contract applies to the required main-page `原文中译稿` and, when explicitly requested, the optional `<paper short name>｜英文原文稿`. The Chinese manuscript must not invent a different citation scheme.

### References block (bibliography)

- In the English manuscript, do not translate any bibliography field. In the Chinese manuscript, the cited paper title may be translated for readability, including when the title was already translated by `pdf2zh-next`; authors, venues, publishers, page ranges, year, DOI/arXiv strings, URLs, and all other bibliographic metadata must remain in the original language and source order.
- **Format**: plain text lines / paragraphs starting with bracket labels such as `[1]`, `[2]`, `[12]`. One reference per line or paragraph.
- **Title delimiters**: enclose each cited paper title in Chinese quotation marks `“...”` so the title is visually distinct from authors, venue, year, and other bibliographic metadata. This applies whether the title is retained in English or translated in a Chinese manuscript.
- **Important references**: when a reference is central to the paper's method, baseline, theoretical foundation, or the user's research context, underline **only the paper title** using the target platform's native underline formatting. In Notion enhanced Markdown, use `<span underline="true">...</span>`; do not underline the citation number, authors, venue, year, URL, or the entire reference entry. Do not overuse this emphasis: mark only genuinely important references.
- **Forbidden formats**: Markdown/platform ordered lists (`1.` `2.` `3.`), bullet lists that replace or hide the bracket numbers, renumbered citations, or Chinese-translated bibliography entries.
- **PDF link suffix (mandatory when a usable PDF URL can be found):** after the full reference text, append `. URL ` (period, space, `URL`, space) — or just ` URL ` if the bibliography text already ends with a period, to avoid `.. URL` — and then a hyperlink whose **display text equals the URL string itself**. Prefer an **arXiv PDF** URL of the form `https://arxiv.org/pdf/<id>` (with or without version, matching the cited work). If no arXiv PDF exists, use the best open PDF (OpenReview, CVF, PMLR, publisher OA, project page) in the same `. URL [url](url)` form. If no PDF can be verified after search, keep the entry without a fake link and mark `PDF link: not found` in the verification log—do not invent URLs.
- **Canonical References line example (Markdown):**
  ```markdown
  [1] Author A, Author B. “Paper title.” Conference/Journal, year. URL [https://arxiv.org/pdf/2401.12345](https://arxiv.org/pdf/2401.12345)
  ```
- **Important-reference example (Notion):**
  ```markdown
  [12] Author A, Author B. “<span underline="true">Paper title</span>.” Conference/Journal, year. URL [https://arxiv.org/pdf/2401.12345](https://arxiv.org/pdf/2401.12345)
  ```
- On Feishu/Notion, render the same structure: `[n]` plain label + original English bibliography text + `. URL ` (or ` URL ` after an existing period) + clickable URL whose visible text is the full URL.

### Body citations

- Preserve every in-text citation that corresponds to the bibliography in the source paper's native style. Author-year citations such as `（Hassan 等人，2019a）` are valid in the Chinese manuscript when that is the source style; an optional English manuscript keeps `(Hassan et al., 2019a)`. When a verified PDF URL exists, link the citation text itself. Numeric citations must remain bracketed and in source positions.
- **Link only the number, never the citation brackets.** The canonical body-citation form is `[[1](https://arxiv.org/pdf/2401.12345)]`: the inner `1` is the hyperlink text, while the outer `[` and `]` are ordinary plain-text citation brackets. The link range must not include either bracket. Do not use `[[1]](https://arxiv.org/pdf/2401.12345)` or any platform form that makes `[1]` the hyperlink text. Target the **same PDF URL** recorded for that `[n]` in References:
  ```markdown
  [[1](https://arxiv.org/pdf/2401.12345)]
  ```
  Multi-cite example:
  ```markdown
  [[1](https://arxiv.org/pdf/2401.12345), [3](https://arxiv.org/pdf/2305.67890)]
  ```
- **Platform read-back check:** after writing to Feishu or Notion, inspect the rendered link range. It must show a plain outer bracket before and after a linked numeral, visually `[1]`; selecting the link must select only `1`, not `[1]`. **On Notion**, never write bare `[[n](url)]`: escape the outer bracket (`\[[n](url)]` / multi `\[[n](url), [m](url)]`) via `notion-doc-workflow/scripts/prepare-notion-citation-markdown.py` before Markdown write—single or multi, the first cite is always the corrupted one. After write, still run `notion-doc-workflow/scripts/fix-notion-citation-rich-text.py <page>` and require `--check-only` to exit 0 before delivery.
- The body link target for numeric `[n]` citations must be **identical** to the URL used after `. URL ` for that same `[n]` in References (same string, not a different landing page). For author-year citations, build an equivalent author-year → PDF URL map and use the same URL in the linked citation text. Prefer arXiv PDF over abstract HTML when both exist.
- Do not leave bare `[1]` without a PDF hyperlink when References already has a verified PDF URL for `[1]`. If References has no PDF for that entry, keep plain `[n]` and record the gap in verification.
- Author-year markers in the source (e.g. `(Smith et al., 2024)` or `（Hassan 等人，2019a）`) may be retained as valid body citations. When the corresponding PDF is verified, link the author-year text itself using the same PDF URL as the matching bibliography entry. The numeric `[n]` link contract remains mandatory only where the paper uses numeric bibliography keys; do not invent numeric links for an author-year-only source.

### Reference / citation verification gate (mandatory)

Before marking the main-page manuscript complete, run an explicit verification pass and record pass/fail in task notes. Repeat it for an optional English manuscript only when that page is published:

1. **References inventory:** list every numeric `[n]` or author-year key present in the paper's References; confirm none were dropped, renumbered, or converted to `1.` lists; confirm no Chinese translation of bibliography text.
2. **PDF URL resolution:** for each numeric `[n]` or author-year key, resolve the preferred PDF URL (arXiv PDF first); spot-check that the URL opens the cited work (title/authors/year match), not a wrong paper or abstract-only page mistaken for PDF when a PDF URL is required.
3. **Suffix format:** each linked entry uses `. URL [url](url)` (or ` URL [url](url)` when the entry already ends with `.`) with display text == URL.
4. **Body coverage:** sample early / middle / late / appendix sections; every numeric citation site that should be `[n]` is present; linked numbers point to the same URL as References for that `n`.
5. **Cross-check:** no body `[n]` links to a URL that References does not use for that `n`; no References URL is assigned to the wrong number.
6. **Failure handling:** fix mismatches before delivery. Unresolvable PDFs are allowed only with an explicit `not found` note—never placeholder or guessed links.

Do not mark the deep dive complete until this gate passes on the main-page Chinese manuscript. If an optional English manuscript is published, it must share the same URL map and pass the same gate before that optional artifact is called complete.

## Formula / Equation Handling

For paper deep dives and complete manuscript pages, formulas are source-fidelity content, not prose to paraphrase.

- Extract formulas from the official full-paper source before writing. For arXiv papers, prefer arXiv HTML / LaTeX source because it usually preserves MathML, TeX annotations, equation IDs, and numbering; use the PDF or a structured PDF parser only as fallback. Do not reconstruct formulas from collapsed platform exports or OCR text when the official formula source is available.
- Preserve inline formulas as carefully as displayed equations. Inline variables, operators, compact expressions, losses, references such as `Eq. (4)`, and symbolic phrases such as `$S$`, `$G$`, `$l(S)$`, `$\bm{x}^{n}$`, or `$\mathcal{L}_{\text{RGB}}$` must stay in inline LaTeX, not ordinary text, translated prose, or backticks.
- During translation, protect inline and displayed formulas with non-translatable placeholders, translate surrounding prose only, then restore the exact TeX from the official source. Do not let machine translation translate variable names, LaTeX commands, `\text{...}` labels, Greek letters, superscripts, subscripts, hats, dots, norms, fractions, sums, products, matrices, or equation tags.
- In platform-neutral Markdown sources, use `$...$` for inline math and `$$...$$` for displayed equations. Map them to native equation blocks in Feishu or Notion and preserve them directly in Obsidian. Keep displayed equations on their own lines with blank lines before and after. Do not wrap formulas in code fences or backticks unless explicitly creating a raw-LaTeX fallback section.
- Preserve equation numbering. Prefer `\tag{n}` when the target renderer supports it; otherwise place a separate plain-text number like `(n)` immediately after the displayed equation. Keep references such as `式 (4)` aligned with the original paper.
- After writing, re-fetch or re-read the target and verify formula fidelity. Inspect samples from early, middle, appendix, and formula-heavy sections, and confirm formulas did not degrade into plain text, lose `_` / `^`, merge with surrounding prose, or become translated words.
- If the target platform cannot render a formula reliably, keep the exact LaTeX source in a labeled `公式 LaTeX 源` block and, for important equations, insert a rendered equation image with a Chinese caption. Mark this as a rendering fallback, not as the preferred final form.

## Output

Use this fixed semantic package on every platform:

- Main page: title must be the verified Chinese paper title only, including the method name when it is part of that title. Do not append status or artifact suffixes such as `原文中译稿`, `中文`, `深度笔记`, `学习页`, `Deep Dive`, `阅读笔记`, or `解析`. Its body is the complete faithful `原文中译稿` and ends with that manuscript. Do not add a `精读稿` section. Do not create child pages by default.
- Main-entry opening block: before `摘要`, place the official English title as an ordinary paragraph, the original English author list and affiliations, and three separate verified links in this order: `最新 arXiv PDF`, `Project Page`, `Code`. Do not place a Chinese title under the English title, and do not put the English title in a heading block (`#`, `##`, `###`, `####`, or a native heading). The page property title remains the Chinese paper title, and the first body heading is `摘要` or the first numbered section. The arXiv link must point to the latest available arXiv PDF version, not merely the abstract/landing page. Project and Code links must point to the official project or repository when available.
- Optional child artifact: `<paper short name>｜英文原文稿`, only when explicitly requested. If created, it must contain the complete original English manuscript and pass its own source/read-back verification.
- Optional artifact: `<paper short name>｜精读稿`, or a clearly separated `精读稿` section, only when the user explicitly requests it in the current task. The main page is complete without it.

Platform mapping for new deep dives:

- Notion (via `notion-doc-workflow`): one self-contained page containing only the complete Chinese manuscript, with native image captions and equations. Do not add a `精读稿`. Child pages and any `精读稿` are optional and explicit-only.
- Obsidian (via `obsidian-doc-workflow`) is an optional local staging or archival surface, not the default durable deep-dive destination.

Feishu deep-dive pages are legacy compatibility targets only. Do not create new Feishu deep dives or keep a synchronized Feishu copy unless the user explicitly asks.

When an optional child artifact is explicitly requested, choose `<paper short name>` as the shortest unambiguous identifier already used by the paper or community.

Do not create a `中文精读稿`, `精读稿`, or main-page `精读部分` unless the user explicitly requests it in the current task. A Paper Card and editable tree belong only inside that requested artifact, kept separate from the source-faithful `原文中译稿`.

Do not omit the main-entry opening title/author/resource block. Keep the English title and author affiliations source-faithful. Do not place a Chinese title under the English title; the page property title carries the Chinese title. Keep the three resource links separate from the translated manuscript prose.

Remove obsolete process/status scaffolding from reader-facing main entries. Sections such as `Source Extraction`, `Deep Dive Structure Status`, long extraction inventories, local MinerU availability notes, and self-referential statements about which linked artifact is complete are working notes, not deep-dive content. Keep durable source links in a compact `来源` section when useful.

The reader-facing main page is the faithful Chinese manuscript: opening title block, abstract, numbered sections, figures, tables, appendices when included, and references. Do not add `精读部分`, `Paper Card`, `论文解析树`, or `Open Questions` after it unless the user explicitly requested a `精读稿`.

## Guardrails

- Do not fabricate paper content when extraction is incomplete.
- Do not merge translation, interpretation, and speculation without labels.
- Do not create an `英文原文稿` page unless the user explicitly requests it; if created, it must be named `<paper short name>｜英文原文稿` and contain the complete English paper text in source order.
- Do not call a page `原文中译稿` unless it is a complete, faithful translation of the source paper rather than a close-reading note. For legacy pages named `中文原文稿`, rename them to `<paper short name>｜原文中译稿` when repairing the hierarchy.
- Do not mark a deep dive complete if the main-page Chinese manuscript is partial, summary-only, selected-excerpt-only, missing References or included appendices/supplements, or missing major figures/tables/captions.
- Do not convert References into platform ordered-list numbering (`1.` `2.`). Keep original labels such as `[1]` visible in ordinary text, and append `. URL [pdf-url](pdf-url)` when a verified PDF URL exists.
- Do not translate bibliography metadata in `原文中译稿`. A cited paper title may be translated, but authors, venue, year, pages, identifiers, URLs, and other reference fields must remain source-faithful.
- Do not leave numeric body `[n]` citations without the shared PDF hyperlink when References already records a verified PDF URL for that `n`; body and References must use the same URL string. Author-year citations do not need to be rewritten as numeric links when the source uses author-year style.
- Do not invent or guess PDF / arXiv links. Unresolved links must be marked `not found` after search, not fabricated.
- Do not translate table cell content in `原文中译稿`; translate only table captions and table notes (表注).
- Do not mark a deep dive complete when HTML and LaTeX availability have not been searched and recorded. Repair the pdf2zh/existing draft and verify the internal English scaffold against usable official HTML or LaTeX before delivery. Missing HTML alone is not a MinerU trigger; both must be unavailable for the relevant material, with searched routes and the PDF fallback authority recorded.
- Do not mark `原文中译稿` complete until the dedicated Chinese terminology correction gate has been run.
- Do not mark the main-page manuscript complete until the Reference / citation verification gate has been run; apply the same rule to any optional English manuscript.
- Do not mark a deep dive complete when supplementary/appendix material has not been searched. If it exists, incorporate it into the main-page Chinese manuscript or record an explicit user exclusion; also include it in any optional English manuscript.
- Do not create a source-link or extraction-status page as a substitute for the main-page `原文中译稿` when the official source is accessible.
- Do not treat long papers as a reason to reduce scope. Split the manuscript and translation by source sections, append incrementally, and verify coverage before final delivery.
- Do not create a separate `英文原文稿`, `中文精读稿`, or `精读稿`, and do not embed a `精读稿` after the manuscript, unless the user explicitly asks in the current task. Their absence is not a completion defect. Adding one without that request is a completion defect.
- Do not cite figures or equations that were not actually extracted or inspected.
- Do not present a paper card as finished unless its problem, method, implementation, conclusion, limitations, and figure claims are grounded in the official full paper; use `Not reported`, `N/A`, or `待核验` instead of guessing.

## Manuscript Completion Gate

Before declaring a deep dive compliant, re-fetch or re-read the complete main page, then verify any explicitly requested optional artifacts separately:

- The main page contains the complete `原文中译稿` and ends with that manuscript. It does not contain `精读稿`, `精读部分`, a Paper Card, `论文解析树`, close reading, or mechanism synthesis unless the user explicitly requested a `精读稿` in the current task. When that request exists, the analytical material stays after the manuscript and is not interleaved with the translation.
- Before `摘要`, the main entry has the English title as an ordinary paragraph, not a heading, then the original English authors/affiliations and separate verified links for latest arXiv PDF, Project Page, and Code in that order. It does not contain a Chinese title under the English title. The page property title is the Chinese paper title.
- The main-page `原文中译稿` mirrors the verified source scaffold section by section and paragraph by paragraph as closely as the editor allows, and has passed the terminology correction gate.
- The source-map audit reports counts for source natural paragraphs, documented reader-edition and user exclusions, mapped target paragraphs, split paragraphs, fused paragraphs, duplicates, omissions, reorderings, and unresolved source IDs. Completion requires zero unexplained mismatches; block-count preservation or heuristic sentence-boundary scans are not substitutes.
- Official source sections, captions, tables, algorithms, appendices/supplements, body citations, and References are present or explicitly excluded by the user.
- References keep original `[n]` labels as plain text (not `1.` ordered lists), remain untranslated in Chinese manuscripts, and use `. URL [pdf-url](pdf-url)` with display text equal to the URL when a verified PDF (prefer arXiv) exists.
- Body citations preserve the source style: author-year citations use linked author-year text such as `（[Hassan 等人，2019a](pdf-url)）` when a verified PDF exists, while numeric citations use `[[n](pdf-url)]` (or multi-cite equivalents). For numeric citations, the outer square brackets are plain text and only `n` is the link text; each URL must match the corresponding References map entry.
- The Reference / citation verification gate has passed for the main-page manuscript; any optional English manuscript has passed independently before being called complete.
- If the Chinese manuscript came from a manually imported `pdf2zh-next` PDF, its page title is the verified Chinese paper title, the opening resource links are present, native captions/equations are restored where supported, and imported formatting defects have been repaired or recorded.
- Source package inventory records arXiv availability, HTML URL/status, venue/publisher PDF status, and supplementary/appendix search result; arXiv HTML / LaTeX / full manuscript sources were preferred when available, and any HTML fallback or absence is explicitly recorded.
- Formulas and inline symbols survive source verification against official HTML/LaTeX/PDF samples from early, middle, formula-heavy, and appendix sections.
- Numbered headings at every depth follow the source section tree, parent sections appear before children, and punctuation is consistent throughout the main manuscript.
- Heading-number punctuation is normalized: full-width `．` is not left in numbered prefixes when the target uses ASCII Markdown/Notion heading text; ordinary Chinese punctuation outside heading prefixes is preserved.
- Structural full-width marks such as `／`, `－`, and `［］` are normalized to ASCII `/`, `-`, and `[]` only outside protected formulas, code, URLs, paths, and escaped sequences.
- For Notion PDF2zh imports, every table, including appendix tables, passed the original-PDF image and Chinese caption read-back gate. For other delivery paths, complex tables passed a visual comparison against the official rendering, with any rendering fallback recorded.
- No `精读稿` audit applies to the default page. If the user explicitly requested a `精读稿`, that artifact exposes both information flow and the causal chain from bottleneck through mechanism to predicted effect and evidence, and its synthesis identifies the decisive evidence, relevant alternative explanations, and at least one counterfactual prediction for removing or simplifying a claimed key design.
- Any remaining missing section, figure, table, formula, or translation block is reported as an incomplete WIP item; do not call the package finished.
