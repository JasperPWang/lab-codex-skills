---
name: notion-doc-workflow
description: Notion document and database workflow for reading, editing, structuring, and verifying pages used by research skills (paper cards, deep dives, surveys, meeting notes, bilingual archives). Use when the user provides a notion.so URL, names Notion as the destination, asks to create or update a Notion page/database, or research-doc-workflow routes a durable write to Notion. Applies Notion-native format deltas so Feishu/Obsidian syntax does not leak into reader-facing content.
---

# Notion Doc Workflow

## Overview

This skill is the Notion delivery adapter for research documents. Content contracts (what sections mean, what counts as complete) stay in task skills such as `paper-card-delivery`, `paper-deep-dive`, `survey-builder`. This skill owns Notion destination resolution, native block representation, narrow writes, and post-write verification.

Always use [`research-doc-workflow`](../research-doc-workflow/SKILL.md) as the platform router. Use this skill only when the durable target is Notion.

## When To Use

- User supplies a `notion.so` / `www.notion.so` URL or Notion page/database ID.
- User explicitly says write to Notion / 写到 Notion.
- An existing durable document already lives in Notion and must be updated in place.

Do not silently redirect a Notion target to Feishu or Obsidian. If Notion tools/MCP/connectors are unavailable, report that Notion must be connected and stop; do not claim a write succeeded elsewhere.

## Tooling

Prefer the available Notion connector / MCP / API tools in the current agent environment:

1. Search or resolve the destination page or database.
2. Fetch the current page (and parent / data source / required properties when creating database rows).
3. Apply the narrowest update that preserves trusted blocks.
4. Re-fetch and verify title, parent/database, properties, section order, links, media, formulas, and content presence.

## Page Icon System

For every Notion page creation, hierarchy build, or explicit icon-cleanup task, read and apply [`references/icon-system.md`](references/icon-system.md). New pages should receive an icon during creation whenever their role or topic can be identified. Use the reference's precedence rules so repeated page types receive the same icon across different repositories.

Preserve an existing icon by default. Do not normalize or replace it unless the user explicitly asks to standardize existing icons. When filling missing icons in a subtree, enumerate the full requested subtree, skip archived/in-trash pages, update only the page `icon` property, and verify that title, parent, and blocks remain unchanged.

If the environment exposes no Notion write path, state the blocker explicitly.

## Shared Write Workflow

For migrations into Notion, follow [research-doc-workflow → Migration Rules](../research-doc-workflow/SKILL.md#migration-rules): “迁移” includes the source root and all descendants by default. Enumerate the source subtree before writing, recreate it as native Notion subpages, and verify every mapped page and parent relationship. A successful root-page write is not completion of a subtree migration.

1. Read the task-specific content skill and keep its semantic contract unchanged.
2. Confirm the Notion destination from the user's URL or explicit instruction.
3. Fetch the current page/database state before editing.
4. Prepare one canonical Markdown draft for the shared body, then convert only Notion-required deltas below.
5. Write with the smallest safe change. For an existing page, especially a PDF-imported page, use native block edits or targeted replacements by known block ID/span. Never use whole-page `replace_content`, full-page Markdown replacement, or delete-and-recreate unless the user explicitly authorizes destructive replacement. If the available write path cannot address a known block or span, stop and report the blocker.
6. Before each write batch, save a recovery snapshot of page properties and the complete block tree, including block types, hierarchy, images, equations, tables, captions, links, and text. Keep the batch small, re-fetch immediately after writing, and stop if untouched blocks or structural counts change unexpectedly.
7. **Notion body citations — write-time escape (required):** canonical drafts still use `[[n](url)]` / `[[n](url), [m](url)]`. Immediately before any Notion Markdown write (`ntn pages create|edit`, MCP markdown update), escape the outer opening bracket so the first cite is not stored as link text `[n`:
   ```bash
   python3 ".tools/skills/notion-doc-workflow/scripts/prepare-notion-citation-markdown.py" draft.md -o notion-ready.md
   # writes \[[n](url)] / \[[n](url), [m](url)] — verified: link text is digits only
   ```
   Do **not** write bare `[[n](url)]` into Notion: single or multi cluster, the importer always absorbs the first `[` into the first link.
8. **Mandatory after any Markdown write that contains numeric body citations:** run the citation rich_text fixer as a safety net (covers older pages and any write that skipped step 7):
   ```bash
   python3 ".tools/skills/notion-doc-workflow/scripts/fix-notion-citation-rich-text.py" <page-id-or-url>
   ```
   Do not treat Markdown re-fetch alone as proof that link ranges are correct; verify via Blocks API / this script (`--check-only` must exit 0).
9. Re-fetch native blocks/properties and verify. Run any content-skill validator that applies to Notion drafts when available. For imported PDF pages, verify that untouched block IDs, block types, hierarchy, media, formulas, tables, captions, and links were preserved.

## Notion Format Deltas

Assume Markdown parity first. Convert only what Notion cannot represent the same way as Obsidian or Feishu:

| Concern | Notion rule |
|---|---|
| Hierarchy | Parent page + subpages, or database relations; do not invent Feishu wiki tokens |
| Callouts | Native Notion callout blocks; do not leave Obsidian `> [!type]` as reader-facing text |
| Metadata | Database/page properties for queryable fields; no YAML frontmatter in reader-facing body |
| Paper-card metadata | Full Paper Card: one paragraph with four logical rows joined by exactly three `<br>` tags. Paper Abstract Card: one resource paragraph with `Paper` / optional `Project` / one of `w.o. code`, `Code`（空仓库）, or `Code`, joined by native hard breaks. Never split either metadata/resource block into separate paragraphs. |
| Math | Native inline/block equations from TeX; keep `$...$` / `$$...$$` only in the intermediate Markdown if the importer maps them to equations |
| Inline code | For paths, filenames, commands, config keys: Notion inline `code` with default/black color (`annotations.color="default"`); do not color code gray/brown/red |
| Images | Native image blocks + native captions; no duplicate caption paragraph after a successful native caption. When converting a web video to GIF, also use `web-video-to-gif`; default to an uncropped 960 px-wide asset and preserve the full source unless the user explicitly requests an excerpt. |
| Wikilinks | Convert `[[Note]]` to Notion page links or plain titles; do not leave Obsidian wikilink chrome |
| References | Keep `[n]` plain labels; append `. URL [url](url)` (or ` URL [url](url)` after an existing period) with display text equal to URL; do not turn References into numbered `1.` lists |
| Body citations | Reader goal: plain outer `[]`, digit-only link text (`6`, not `[6`). Canonical draft: `[[n](pdf-url)]` / `[[n](url), [m](url)]`. **Notion write form:** escape the outer `[` → `\[[n](url)]` / `\[[n](url), [m](url)]` via `scripts/prepare-notion-citation-markdown.py` (single and multi: the first cite is always the one Notion corrupts). After write, still run `scripts/fix-notion-citation-rich-text.py <page>` until `--check-only` exits 0. The fixer splits `text.content` >2000 and sanitizes nested/overlong `link.url`. Rare mangled blobs (`[[[[9](url)](url)…`) may need a one-block manual rewrite. |
| Editable trees | Nested headings/toggles, linked subpages, or supported embeds; not Feishu whiteboard tokens |
| Dataset structure | Keep storage paths, sample visualizations, and the split section visible. Use a train/val/test table, or a per-method evaluation-protocol table when the dataset has no official split. Put the directory tree in a collapsed toggle titled `数据集结构`; do not leave `<details>` tags or an expanded tree in the reader-facing page. Sample figures are native images with captions |

## Forbidden Cross-Platform Residue

Reader-facing Notion pages must not contain:

- Feishu Docx/XML fragments, `block_id`, `docs +media-insert` scratch, or Feishu whiteboard PlantUML dumps meant only for Lark boards
- Obsidian `> [!paper]` / other callout fences left as literal Markdown when a native callout was intended
- YAML frontmatter fences (`---\nkey:`) as visible body text
- Absolute machine paths, `.tools/tmp/`, MinerU scratch directories, `EW_IMG_…`, or `![[wikilink-image]]` vault embeds
- Paper-card metadata split into four separate Notion paragraphs

## Native Caption Gate

For new Paper Cards and Feishu migrations, normalize only the completed `image.caption` array, after converting links, equations and annotations and before serializing the native image block. Use [clean_caption](scripts/notion_caption_edges.py) or pipe one array through `python3 scripts/notion_caption_edges.py --clean` from this skill directory. Remove CR/LF blank lines only at the outer edges across runs; do not trim each run or flatten to plain text. Do not apply this to metadata or body paragraphs. A cleaned but empty required caption still fails source-completeness checks.

For Markdown-based creation, keep the block separator outside the caption. For either write path, check each new/migrated image on native read-back (including paginated/nested column children): pass its unmodified caption array to the same CLI **without** `--clean`. Exit 0 means clean edges, 1 means an outer break, 2 means invalid input. Require zero edge failures as well as source fidelity; a trimmed comparison or a Markdown preview is not evidence.

## Paper Cards on Notion

Content and field rules: [`paper-card-delivery`](../paper-card-delivery/SKILL.md). This skill only maps them to Notion:

- Determine whether the requested unit is a full Paper Card or a Paper Abstract Card; do not mix their schemas.
- Full Paper Card: title as Notion heading; metadata as one hard-break paragraph; native image + caption; then seven bullet slots.
- After write, re-fetch and confirm the metadata region is **one** paragraph containing three newline/hard-break characters.
- Verify no Obsidian asset-path labels remain in visible text.

### Paper Abstract Cards on Notion

- Use a Notion `heading_4` block for the exact official English title.
- Store `Paper：https://…`, optional `Project：https://…`, and the code state in one paragraph block with native line breaks. Follow `paper-card-delivery`: `w.o. code`, `Code：https://…（空仓库）`, or `Code：https://…` after checking repository contents. Link the URL span and keep `（空仓库）` outside the link; verify rich-text links through the Blocks API.
- Follow with one paragraph containing the complete Chinese translation of the official abstract.
- Use native image blocks and native captions containing complete Chinese translations of the original captions. Do not add duplicate caption paragraphs.
- One image remains a normal image block. For two images, create one native `column_list` containing two equal-width `column` blocks with one image in each. For three or more images, use successive balanced two-column rows unless preserving an existing user-designed layout.
- Before changing an existing abstract card, fetch the complete nested block tree. Preserve correct user-authored `column_list` / `column` structures and do not flatten, recreate, or resize them merely to enforce the default.
- After writing, re-fetch nested children and verify heading type, one resource paragraph, rich-text link objects, abstract presence, image count, column count/order, and caption association.

## Deep Dives / Surveys / Meetings

- Structure and completion standards come from `paper-deep-dive`, `survey-builder`, or the relevant content skill.
- Deep-dive Notion mapping: one self-contained main page whose body is only the complete `原文中译稿`. Do not append `精读稿`, `精读部分`, a Paper Card, an editable tree, close reading, or mechanism synthesis unless the user explicitly requests a `精读稿` in the current task. `英文原文稿` and `精读稿` are optional and explicit-only. Use native equations and images. A missing `精读稿` is the required default, not an incomplete page.
- Meeting notes follow [`feishu-doc-workflow`](../feishu-doc-workflow/SKILL.md) Meeting Notes even when the durable page is Notion. The dated page has exactly two children: `notes` and `原始材料：千问纪要与原文`. Do not add sibling children named `纪要` or `原文`; if a long transcript needs its own page, nest it under the archival page. Do not add a report footer that mentions those two children again; Notion already lists them. When `replace_content` must keep children, include only those two `<page>` tags.
- Preserve existing Notion layout and media unless the user asks to restructure.

### Manually Imported `pdf2zh-next` Pages

Treat a manually imported translated PDF as a draft. For a deep-dive translation page:

For the `pdf2zh-next` imported-page repair path, the existing Chinese manuscript page is the primary deliverable, and the deliverable stops at that manuscript. Do not create `英文原文稿`, a `精读稿` child page, or a main-page `精读部分` unless the user explicitly requests that artifact in the current task. Apply the source-fidelity, formula, figure/caption, table, appendix, reference/citation, and read-back checks to the Chinese manuscript itself. Do not add or repair a Paper Card, `论文解析树`, or close-reading notes as part of this repair. This is the same manuscript-only delivery used for new Notion deep dives.

- rename the page property to the verified Chinese paper title; keep the official English title in the opening block as an ordinary paragraph, not a heading; do not place a Chinese title under the English title;
- add the latest arXiv PDF, Project Page, and Code links above the abstract when those resources exist; do not add child-artifact links by default on this imported-page repair path;
- restore heading levels from the source paper and reconstruct every paragraph boundary from the verified source map (HTML/LaTeX first; PDF fallback below). Repair PDF-induced paragraph splits, falsely fused paragraphs, reordered columns, duplicated overlap, headers, and footers across the complete manuscript rather than sampling only major sections. Use Chinese punctuation and adjacency only to locate candidates; never use them as the final boundary authority when HTML/LaTeX is available;
- normalize numbered headings at every depth from their prefixes rather than imported font levels: `N` is a top-level heading, `N.M` a subsection, `N.M.K` a sub-subsection, and the same component-count rule continues deeper. Convert full-width heading punctuation `．` to ASCII `.` before parsing, so `4．2．方法` becomes `4.2. 方法`. In ordinary structural text, convert `／` to `/`, `－` to `-`, and citation/list brackets `［］` to `[]`; protect formulas, code, URLs, paths, and backslash-escaped sequences before cleanup and restore them exactly. Preserve unrelated Chinese punctuation in prose. Use one punctuation style throughout, defaulting to `N. Title` / `N.M. Subtitle` unless the source consistently uses `N Title` / `N.M Subtitle`;
- convert inline/display formulas to native Notion equations where possible, preserving exact TeX when native conversion is unavailable;
- use native image captions for complete translated figure captions and do not leave duplicate caption paragraphs;
- before writing native image captions, sanitize parser-sensitive escaped citation markers such as `\[33\]` inside the caption only (use ordinary visible parentheses if required); keep the manuscript body citations unchanged and verify the caption survives fetch/read-back;
- keep author emails as ordinary visible text; do not intentionally add Markdown/`mailto:` links or code formatting. For contact fields, check the outgoing and returned rich_text with [check_author_email.py](scripts/check_author_email.py) via stdin JSON (one literal source address per check: `{"address":"lab@example.org","outgoing":[...],"readback":[...]}`; omit `readback` only for preflight). For existing contacts without an outgoing record, verify the visible text and style manually; do not infer who added a link. Do not reformat a matching address to defeat platform auto-linking;
- for the opening resource block of a deep-dive Chinese manuscript only, omit a standalone `来源` label and make each link's visible text equal to its URL; do not apply this rule to English manuscripts or general Notion documents;
- apply the [PDF2zh table image rule](../paper-pdf2zh-notion-import/SKILL.md#table-images-in-the-imported-manuscript) to every table: reuse a verified, legible screenshot or crop the matching original PDF. Keep cells unchanged and put the Chinese title and notes in the native image caption. Do not reconstruct an editable table unless explicitly requested;
- verify the actual image and caption on read-back before removing confirmed duplicate import fragments or fused caption text. Preserve user edits;
- in References, allow the cited paper title to be translated, but keep authors, venue, year, pages, identifiers, URLs, and other metadata in the source language; restore one reference per paragraph and the shared body-citation PDF URL map.

After repair, fetch the page again and verify title, links, headings, formulas, captions, tables, references, and citation URLs. Do not report the import as a completed deep dive until this read-back passes.

For a `pdf2zh-next` repair, the final read-back must also compare fresh Notion blocks with the verified source map for each component and report zero unexplained missing, duplicate, split, fused, or reordered source paragraphs. Preserving image/table/equation counts does not prove prose fidelity. Follow [PDF2zh step 1](../paper-pdf2zh-notion-import/SKILL.md#1-resolve-and-verify-the-source) separately for main text and supplements. A PDF-only map needs documented searches and visual verification against the official PDF, not extraction heuristics. Account separately for reader-edition and user-approved exclusions.

## Workspace Hygiene

- Keep downloads, MinerU outputs, and fetch dumps under `.tools/tmp/<task-slug>/` (or system temp), not the vault root.
- Delete task-local scratch after the Notion page is re-fetched and verified, unless the user asks to keep audit artifacts under `.tools/outputs/<task-slug>/`.

## Acceptance Checklist

- Destination is Notion (URL or explicit instruction), not a silent redirect.
- Newly created pages and icon-cleanup targets follow `references/icon-system.md`; existing icons are preserved unless replacement was explicitly requested.
- Content-skill contract passes without Notion-specific omissions.
- Title, parent/database, properties, section order, links, formulas, media, and captions verified via re-fetch.
- For migrations, the full source subtree is enumerated and mapped to verified Notion pages with matching parent-child relationships, unless the user explicitly narrowed the scope; report unresolved descendants rather than declaring completion.
- No Feishu/Obsidian syntax residue in reader-facing content.
- Paper-card metadata (if any) is one paragraph with three hard breaks.
- Response names Notion and the actual write/verify status.
