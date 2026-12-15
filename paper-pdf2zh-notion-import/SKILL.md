---
name: paper-pdf2zh-notion-import
description: Import a paper's original and pdf2zh Chinese PDFs into Notion, or repair an already imported Chinese manuscript through source verification and live Notion read-back. Use for a new paper import or a request to fix or finish an existing pdf2zh paper page.
---

# Paper PDF2ZH to Notion Import

This is the canonical workflow for importing a paper PDF and its `pdf2zh` Chinese translation into Notion. It is a delivery workflow, not merely a file upload. The imported PDF page is a draft until the Chinese manuscript has passed two independent repair/read-back rounds.

Use [`paper-deep-dive`](../paper-deep-dive/SKILL.md) for source fidelity, formulas, figures, tables, references, and the final Chinese manuscript standard. Use [`notion-doc-workflow`](../notion-doc-workflow/SKILL.md) for Notion page verification. The default is local pdf2zh translation followed by repair against arXiv HTML or LaTeX, with [`pdf`](../pdf/SKILL.md) for visual verification. MinerU is only a fallback extraction tool when neither usable HTML nor LaTeX can be found for the relevant main-paper or supplementary material; it is not a prerequisite. Reuse an existing pdf2zh/imported draft when repairing or migrating.

## Trigger

Use this skill when the user provides any of the following:

- an arXiv PDF URL;
- an arXiv identifier or paper title;
- a request to download a paper, run `pdf2zh`, and import the Chinese paper into Notion;
- a request to repair a previously imported `pdf2zh` Chinese paper page.

The default target is the Notion page explicitly supplied by the user. If no target is supplied, stop and ask for the target page before uploading anything.

## Local-First Repair Execution

For this user's pdf2zh repairs, minimize hosted-model usage: use deterministic local scripts for source extraction, structural checks, protected content, and Notion operations; prefer the user's A800 **Qwen3.5-27B BF16** for source-grounded prose repair and semantic review; if there is insufficient free A800 VRAM, the user's verified 3090 Qwen service is the local fallback. Read [Local-First Repair](references/local-first-repair.md) before dispatching repair work. Return compact coverage/error reports to the coordinating conversation instead of repeatedly loading full papers and block dumps. This changes execution placement, not the deep-dive acceptance standard. Do not silently fall back to a hosted LLM when the local model is unavailable.

## Canonical Notion Hierarchy

Import directly into the exact Notion page supplied by the user:

```text
User-specified Notion destination
└── Chinese PDF child page
```

Do not create an intermediate Paper container page, staging page, or extra wrapper page. The native Notion PDF importer creates the child page automatically when the import location is set to the supplied destination. Do not move the imported page afterward merely to introduce another hierarchy layer.

The original English PDF is normally kept local for source verification and is not imported. Import additional PDF variants only when the user explicitly requests them.

## File Naming

Rename the imported PDF pages after import, or rename the local PDFs before import when Notion preserves the filename:

- Original English PDF: the verified original English paper title exactly, without `.pdf` in the Notion page title.
- Chinese PDF: the verified Chinese paper title exactly, without `.pdf` in the Notion page title.
- Optional bilingual PDF: `English Title｜中英对照` only when the user explicitly asks to retain it.

Do not use `D4RT.pdf`, `D4RT.zh.mono.pdf`, `paper.pdf`, `translated.pdf`, `BabelDOC`, or temporary filenames as reader-facing Notion titles.

## End-to-End Procedure

### 1. Resolve and verify the source

1. Resolve the paper from the supplied arXiv URL, identifier, or title.
2. Download the latest arXiv PDF and save all `pdf2zh` outputs directly under `/Users/wangpu/Downloads/`. Use a task-specific subdirectory such as `/Users/wangpu/Downloads/<task-slug>/` to avoid collisions. Do not save paper conversion outputs under the vault or `.tools/tmp/`.
3. Record the verified English title, Chinese title, authors, arXiv ID/version, and source URL.
4. Resolve and archive the official arXiv HTML and LaTeX source when available. They are the semantic and structural authority for the repair, not optional spot-check material. Use the rendered PDF to verify visual content, numbering, page completeness, and printed layout. For placement in Notion, follow the [manuscript fidelity rule for figures and tables](../paper-deep-dive/SKILL.md#manuscript-fidelity-requirements): record the owning section and explanatory paragraph in the source map, not just the PDF page. Treat `pdf2zh`, OCR, MinerU, and the imported Notion blocks strictly as a draft to be reconciled against those official sources.
5. Before editing, build a source map that inventories every source section, subsection, natural paragraph, display equation, inline formula span, figure/caption, table/title/note, algorithm, footnote, appendix/supplement item, citation, and reference. Assign stable source IDs and map each existing Notion block to one or more source IDs. Record missing, duplicated, split, fused, reordered, or corrupted blocks explicitly.
6. If official HTML and LaTeX disagree with extracted PDF text, prefer LaTeX for logical structure, paragraph boundaries, formulas, citations, labels, and captions; use official HTML as the rendered semantic cross-check; use the PDF to resolve visual placement and completeness. Never infer a source paragraph boundary from Chinese punctuation or adjacent Notion blocks when HTML/LaTeX is available.
7. If neither usable HTML nor LaTeX is available after search, record the searches and use the official PDF as the authority; MinerU may provide a fallback extraction scaffold. Apply this test separately to supplements, checking the arXiv LaTeX package for appendix/supplement content. In that fallback path, derive and visually verify the source map from the official PDF, and use fresh PDF/source-map checks in both repair rounds instead of requiring nonexistent HTML/LaTeX. Missing HTML alone does not justify MinerU.
8. Do not infer identity from a filename alone. If the title cannot be verified, stop before importing.

### 2. Run pdf2zh

1. Run the established `pdf2zh` / `pdf2zh-next` (BabelDOC) toolchain on the downloaded original PDF. Resolve the actual execution host, entrypoint, and installed versions; do not assume the Mac and a server share an installation. Before generating a new translation, read [Terminology Workflow](references/terminology-workflow.md), collect and review the paper's terminology, and select its engine-compatible translation path. Reuse an existing draft when the task is repair rather than regeneration.
2. **Hard policy: do not translate figure interiors or tables.** Lab default matches [`paper-deep-dive`](../paper-deep-dive/SKILL.md): translate body prose; keep **all table content** (headers and body cells) in the original English; keep **in-figure labels/annotations** in English. Figure/table **captions and notes** (图注/表题/表注) may be Chinese in the final Notion manuscript, but `pdf2zh` must not OCR/translate table bodies or figure interiors. Encode this in the CLI every run (do not trust GUI-saved `~/.config/pdf2zh`—defaults often leave `translate_table_text = true`):
   - **Tables off:** always set `PDF2ZH_TRANSLATE_TABLE_TEXT=false`. Installed default is `true` and would translate table text. Never run with table OCR enabled. (CLI quirk: bare `--translate-table-text` is argparse `store_false` when default is true, so passing it also *disables*—prefer the env var for readable intent; do **not** pass the flag thinking it enables translation.)
   - **Graphic-line protection:** `--figure-table-protection-threshold 0.9` controls protection of graphic lines/curves during cleanup, not whether figure text is translated. A higher threshold requires more covered area and does not strengthen protection. Preserve figure text through the validated figure-protection entrypoint/layout filtering and inspect the output; the threshold is not a substitute for that check.
   - Text embedded in raster pixels normally remains part of the image; OCR and vector-text layers require separate checks. If figure labels or table cells change, correct the actual PDF before calling that PDF compliant. Repair of the later Notion manuscript is a separate check.
3. Bing draft invocation (Bing remains the lab's preferred draft engine; it cannot consume `--glossaries` in the verified 2.9.0 installation). Use the established figure-protection entrypoint in place of the executable below where configured. For a glossary-capable LLM path, follow [Terminology Workflow](references/terminology-workflow.md#translate-with-the-reviewed-glossary); do not pass `--glossaries` to Bing or silently change services just to enable it:

```bash
PDF2ZH_TRANSLATE_TABLE_TEXT=false pdf2zh "$ORIGINAL_PDF" \
  --bing \
  --lang-in en \
  --lang-out zh-CN \
  --no-auto-extract-glossary \
  --no-dual \
  --figure-table-protection-threshold 0.9 \
  --watermark-output-mode no_watermark \
  --output "$OUTDIR"
```

   Require a `*.mono.pdf` (or the user-requested variant) under `$OUTDIR`. Confirm the run log / settings show table-text translation **disabled**. Here `--no-auto-extract-glossary` describes this engine path; it does not waive terminology collection, review, or PDF audit.
4. Retain the original PDF and the translated Chinese PDF until Notion import and verification are complete.
5. If both mono and dual outputs exist, choose the variant according to the user's request. Default to the Chinese mono PDF for the Chinese manuscript page. The original English PDF is used for verification and is not imported unless the user explicitly requests it.
6. Treat all pdf2zh output as draft material. It is not compliant merely because the PDF opens or the translation is readable.

### 2a. Check and correct terminology in the actual Chinese PDF

Complete [Terminology Workflow](references/terminology-workflow.md#audit-and-correct-the-output-pdf) before importing a newly generated PDF as the verified version. Check terminology against the reviewed glossary across the actual translated body, captions, and appendix/supplement prose, and render affected pages after any correction to verify layout, formulas, and protected English figure/table text. Record the PDF version/hash, reviewed glossary, coverage, issues, corrections, and final status. An extracted glossary, a successful translation run, and corrected Notion prose are not evidence that the PDF itself has passed. If a user explicitly wants an uncorrected draft imported, record that state and its unresolved issues; do not label the PDF verified.

### 3. Import directly into the specified Notion page

Use **Notion desktop**, not a browser tab, Notion API, CLI, or Markdown import, for the PDF import operation. The user specifically expects Notion's native PDF importer to create child pages.

1. Open the user-specified destination in the Notion desktop app.
2. Use that page's `Actions` menu → `Import` → `PDF`.
3. Confirm the import location is exactly the user-specified destination page. Do not create an intermediate container page.

### 4. Import the PDF as a child page

Import only the Chinese pdf2zh PDF into the user-specified destination page. Notion will create the paper as a child page. Do not import the original English PDF unless explicitly requested; English source material is only for verification.

For each file:

1. Select the file in the native macOS file picker.
2. Confirm the Notion dialog says `Import location: <user-specified destination page>`.
3. Continue the import and wait until Notion reports `Import complete`.
4. Return to the supplied destination page and verify the new child link exists.
5. Rename the child page to the verified Chinese title.

Do not paste the PDF into the body of the destination page. Do not use a browser upload control if the Notion desktop importer is available. Do not report completion while Notion still says `Import in progress`.

### 5. Repair the Chinese imported page: two mandatory rounds

The imported Chinese page is only a draft. Perform two distinct repair rounds, with a fresh read-back between them.

#### Default repair scope and stopping rule

- A request such as “修复这篇导入稿” means repair the entire Chinese manuscript on the identified Notion page through acceptance in the current task. Examples of defects are leads, not a limit on coverage. Honor an explicit narrower scope, audit-only request, or pause; do not regenerate the PDF or edit unrelated pages.
- Track pending, verified, and blocked source IDs in the task checkpoint. After each safe batch, read back its blocks, update the checkpoint, and take the next pending batch without waiting for “继续”. A progress update, a clean sample, or the end of Round 1 is not a handoff.
- Two rounds are the minimum, not a stopping condition. If the independent audit finds a defect, repair the affected blocks, fetch their current contents and neighbors again, and re-run the failed checks and full-scope reconciliation on the final page state. Deliver only when every applicable check in step 6 passes for the requested scope, with any user-accepted exceptions named explicitly.
- If one passage is blocked, record its source/block IDs, evidence, and attempted remedies; finish every independent safe item before reporting what is still blocked. If page identity, permissions, or write integrity is in doubt, stop affected writes immediately. Never bypass the write safeguards below to reach acceptance.

During structure repair, restore the [run-in heading convention](../paper-deep-dive/SKILL.md#imported-pdf-translation-repair-path) for short paragraph labels flattened into body text by the import.

Apply the same skill's reader-edition back-matter rule: omit standalone acknowledgments and contributor biographies, including biography-only images and links. Record these as intentional omissions in the completeness audit; verify the adjacent retained sections after removal.

**Write-back safety requirement.** Never use the raw serialized text returned by a Notion connector as page content. If a connector response wraps the page in JSON, parse the outer JSON first, then extract only the content between the actual `<content>` markers. Before any write, verify that the extracted string starts with the page's paper content rather than connector metadata or another app's accessibility tree.

**Hard no-whole-page-rebuild rule.** An already imported PDF page is a structured document, not a Markdown reconstruction target. Unless the user explicitly authorizes destructive replacement, never use `replace_content`, whole-page Markdown replacement, or a full-page delete-and-recreate operation. Default to native block edits or targeted replacements by known block ID/span. Before each repair batch, save a recovery snapshot of page properties and the complete block tree, including block types, images, equations, tables, captions, links, and text. Keep each batch small and re-fetch immediately after writing. If block counts, heading levels, image/equation/table counts, captions, or untouched block IDs change unexpectedly, stop and report the mismatch; do not continue writing. If the available tool can only perform a whole-page replacement, stop and report the blocker instead of using it.

#### Table images in the imported manuscript

- For every table, including simple and supplementary tables, use a clear crop from the matching original paper or supplement PDF as the reader-facing table. First compare any existing screenshot with the printed table: if it is correct, complete, and legible, reuse its Notion image block; update only its caption or placement if needed. Otherwise crop the original PDF, not the translated PDF, an OCR reconstruction, or a newly typeset table.
- Keep the table number, row and column headers, values, symbols, emphasis, and footnote markers faithful to the source; do not translate or redraw the cells. Exclude surrounding prose and separately printed titles/notes from new crops. Attach the original table number and the complete Chinese translation of its title and notes once in the native image caption, not again as body paragraphs. For a continued table, include every part in order.
- Build an additional editable table only if the user explicitly requests one. The absence of a native table is not a defect. After verifying the image, remove only confirmed import debris such as a duplicate pipe-table fragment; do not delete a user-maintained table or annotations to enforce the display default.
- In the final live read-back, inspect the actual image and caption for each source table at its mapped passage. Check every edge, all rows and columns, legibility at reading size, and caption/footnote correspondence against the original. If a verified image cannot be obtained, record the affected table as unresolved rather than silently substituting an editable table.

#### Round 1: structural and source-fidelity repair

Use the source selected in step 1 for each component in both rounds: official HTML/LaTeX where usable, otherwise a visually verified official PDF map after documented searches. Repair:

- verified Chinese page-property title and opening English title/author/resource block; the English title is an ordinary paragraph, not a heading; do not place a Chinese title under the English title;
- manuscript-only scope: do not add `精读稿`, `精读部分`, a Paper Card, `论文解析树`, close reading, or mechanism synthesis; leave an existing `精读稿` untouched unless the user asks to remove or revise it;
- heading hierarchy and source order;
- broken paragraph joins, duplicate headers/footers, and conversion residue;
- all figures, figure images, complete translated captions, and figure placement;
- all tables and their titles/notes, following the [table image rule](#table-images-in-the-imported-manuscript); verify cell boundaries against the original image, not by reconstructing rows in Notion;
- inline and display formulas, equation numbers, symbols, superscripts, subscripts, and tags;
- references and body citations, with citation labels as plain `[n]` chrome and only `n` as the link text when linked;
- appendices, supplementary sections, algorithms, and reference lists;
- author emails as ordinary visible text, not intentionally linked or code-formatted.

**Mandatory paragraph-boundary reconstruction.** Reconstruct the manuscript against that source map paragraph by paragraph. Each source natural paragraph must correspond to one coherent target paragraph unless a native figure, table, algorithm, or display-equation block necessarily interrupts it. Merge PDF column/page-break fragments; split falsely fused source paragraphs; remove repeated overlap introduced by page headers, footers, captions, or column extraction; and preserve the original paragraph order. Chinese grammar, paragraph length, punctuation, and visual adjacency are only anomaly detectors and may not serve as the final authority. Do not preserve a `pdf2zh` block boundary merely because it already exists in Notion.

**Mandatory full-content reconciliation.** Apply the same source map to headings, prose, inline and display math, figures/captions, tables/titles/notes, algorithms, footnotes, appendices/supplements, citations, and References. A repair that validates only block counts or selected formulas is incomplete. For every source ID, record exactly one of: mapped and verified; intentionally omitted with the reader-edition rule or explicit user exclusion recorded; or unresolved with an explicit reason.

Use the selected authority to correct formulas, captions, references, and structure; use the PDF to verify visual placement and page completeness. Preserve images already present unless the source comparison proves they are wrong or missing. Never remove an image just to simplify formatting.

Apply the [figure framing gate](../paper-deep-dive/SKILL.md#manuscript-fidelity-requirements) before accepting imported or replacement images. In particular, compare the delivered canvas with the printed PDF figure; a reachable official image can still include margins or panels that the paper cropped away. Verify the image itself after write-back, not just the block and caption.

#### Round 2: independent audit and correction

Audit the whole requested scope against the source map and fresh Notion blocks. In addition to that reconciliation, make targeted checks at these locations:

- the opening pages and abstract;
- at least one formula-heavy middle section;
- every figure/table-heavy section;
- the final discussion/conclusion;
- every appendix/supplement section;
- the full reference list and several body citations.

Search specifically for `Invalid equation`, malformed `$`, duplicated `$$`, `[n` used as link text, missing `]`, `待补`, `TODO`, `EW_IMG_`, raw `file://`, MinerU paths, duplicate captions, broken table pipes, untranslated generic technical terms, and page-order jumps. Correct every confirmed issue against the source. If a visual or formula cannot be reliably represented natively, keep the exact source LaTeX or an official PDF/HTML image as the fallback and label the fallback.

Before any Notion Markdown write that inserts or rewrites numeric body citations, escape the outer bracket (Notion always turns the first cite into link text `[n` otherwise):

```bash
python3 ".tools/skills/notion-doc-workflow/scripts/prepare-notion-citation-markdown.py" draft.md -o notion-ready.md
# then write notion-ready.md (contains \[[n](url)] / \[[n](url), [m](url)])
```

After the write, run the rich_text fixer as a safety net before claiming Round 2 complete:

```bash
python3 ".tools/skills/notion-doc-workflow/scripts/fix-notion-citation-rich-text.py" <chinese-page-id-or-url>
python3 ".tools/skills/notion-doc-workflow/scripts/fix-notion-citation-rich-text.py" <chinese-page-id-or-url> --check-only
```

`--check-only` must exit 0. Do not trust Markdown export alone for link ranges.

Two rounds means two full source/read-back cycles, not two passes over the same stale export.

Round 2 must independently re-run the source-map coverage and paragraph-boundary comparison by reopening the selected official sources and fetching fresh Notion blocks. A heuristic scan for short blocks, unfinished Chinese sentences, or unchanged media counts is insufficient. The completion record must include source-paragraph count, documented exclusions, mapped target-paragraph count, missing/split/fused/duplicate/reordered mismatch counts, and unresolved source IDs; all mismatch and unresolved counts must be zero unless the user explicitly accepted a documented exception.

### 6. Verify the package

Before delivery, verify all of the following in Notion:

- destination page contains the intended Chinese PDF child page directly under it;
- child page titles use paper titles, not temporary filenames;
- Chinese page has complete source-order content, not only a summary or selected sections;
- for every figure and table, re-read the actual neighboring Notion blocks: confirm the visual is at its mapped passage, its number matches the text, and its caption and notes remain attached without interrupting a paragraph or equation; for every table verify the delivered image and Chinese caption against the original PDF as described above;
- inline formulas render as inline formulas; display formulas are centered/native where supported and preserve numbering;
- body citations use plain outer brackets and digit-only link text (Blocks API / `fix-notion-citation-rich-text.py --check-only` must pass; do not trust Markdown export alone);
- references are numbered paragraphs, not accidental bullet lists;
- appendix and supplementary content is present;
- no raw local paths, temporary filenames, or migration artifacts remain;
- the page was re-read after the second repair round.
- for a newly generated PDF, its terminology collection/review, engine-compatible glossary path, and actual PDF audit/correction are recorded; unresolved PDF issues are not concealed by later manuscript repairs;
- no whole-page replacement or delete-and-recreate operation was used without explicit user authorization;
- each repair batch had a pre-write recovery snapshot and a post-write block-level re-fetch;
- untouched sections retained their block types, hierarchy, media, formulas, tables, captions, and links.
- the step 1 source map accounts for the full requested scope, including separate source decisions for supplements and an explicit record of permitted omissions;
- every in-scope source natural paragraph has been reconciled to the target page, with zero unexplained split, fused, duplicated, omitted, or reordered paragraphs;
- completion was not inferred from Chinese sentence heuristics, block-count preservation, or PDF text extraction alone.

If any applicable item fails, keep the task open and follow the default repair stopping rule above. Do not call the initial PDF import the final result.

### 7. Clean up local artifacts

Only after Notion import and the second repair/read-back pass succeed:

1. Delete disposable pdf2zh intermediate output, MinerU Markdown, page images, and temporary conversion files. Retain the reviewed glossary and terminology audit with the translation records unless the user requests their removal; they are reusable evidence, not disposable extraction intermediates. Do not create extra Notion pages for them unless requested.
2. Keep the original source PDF only if the user explicitly wants a local copy; otherwise delete it too.
3. Never delete the Notion pages or their uploaded content as part of local cleanup.
4. Report which local artifacts were removed and which, if any, were retained.

## Failure Handling

- If Notion desktop is unavailable, do not silently substitute browser/API/CLI import. Report the blocker.
- If the native file picker is open, re-query the current app state before every click; element indices change after selection and upload progress.
- If an import is still processing, wait and poll until `Import complete` or an explicit error.
- If the wrong page was selected as import location, stop and correct the location before uploading the next file.
- If a paper title, arXiv version, or Chinese translation cannot be verified, stop before renaming or delivery.
- Length, difficulty, or the number of batches is not a blocker. End short of acceptance only on an explicit user stop or when no further authorized, safe work is possible. In that case report **incomplete**, the verified scope, remaining source/block IDs (or the inaccessible scope), what was tried, and the specific input, access, or service recovery needed to resume. Retain the checkpoint; do not claim two-round acceptance or run success-only cleanup.

## Compact Completion Report

The final response should state:

- source paper and arXiv version;
- Notion destination and direct Chinese child-page link;
- English source PDF path used for verification, when retained locally;
- for successful repairs, the verified scope, source-map coverage, final live read-back result, and unresolved count; label a scoped repair as such rather than certifying the whole page;
- local pdf2zh/MinerU cleanup status;
- any remaining verified limitations.
