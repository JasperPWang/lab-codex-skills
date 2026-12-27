---
name: research-doc-workflow
description: Route creation, editing, migration, and verification of research documents across Feishu/Lark, Notion, and Obsidian/Markdown while preserving content contracts, hierarchy, formulas, images, captions, links, and source provenance. Use whenever a task-specific research skill writes or normalizes paper cards, deep dives, surveys, experiment reports, bilingual source archives, daily reviews, meeting notes, or wiki pages, or whenever the user names Feishu, Notion, Obsidian, a wiki/page URL, or a local Markdown destination. Routes to feishu-doc-workflow, notion-doc-workflow, or obsidian-doc-workflow.
---

# Research Document Workflow

## Core Contract

For new or substantially rewritten prose, use the [shared editorial checks](../anti-ai-slop/SKILL.md) once before delivery. Leave faithful transcription, archiving, migration and platform conversion unchanged.

For newly authored page titles, subtitles and section headings, apply the [shared title guidance](../anti-ai-slop/SKILL.md#自拟标题) across platforms. Read the outline on its own, then verify heading levels and wording in the saved document. Preserve source titles and user-specified labels.

Keep research content standards independent from storage platforms. Use one canonical Markdown-first document for the shared body: headings, paragraphs, lists, block quotes, links, tables, code blocks, and LaTeX formulas should remain the same unless the target demonstrably requires a small conversion. The task-specific skill owns what the document means and which sections are required; this skill selects the destination backend, loads the matching platform adapter, applies only the necessary platform deltas, performs the write, and verifies the durable result.

Do not create separate Feishu, Notion, and Obsidian versions of the same **content** skill or template. Maintain one Markdown structure and three thin delivery adapters (`feishu-doc-workflow`, `notion-doc-workflow`, `obsidian-doc-workflow`) so field definitions, evidence standards, wording, and acceptance gates cannot drift.

## Platform Resolution

Routine experiment plans, logs, results and reviews stay on the project server under [experiment-report-writing](../experiment-report-writing/SKILL.md). Do not ask for a platform or infer publication from an existing URL. For Notion, route only the scope of a user-confirmed iteration or milestone, or an explicit request to write there. Other document types keep their existing routing.

Resolve the target in this order:

1. Explicit user instruction (`写到飞书` / `写到 Notion` / `写到 Obsidian/vault`).
2. URL or path in the request (`feishu.cn` / `larksuite.com` → Feishu; `notion.so` → Notion; vault `.md` path / WorldModelVault folder → Obsidian).
3. Platform of an **existing** durable document being updated (never silently migrate).

The user normally supplies a link or an explicit destination. If none of the above resolves a single platform, ask one concise destination question. For a new `deep dive` without an explicit destination, use Notion. Do not silently duplicate across platforms.

Never silently migrate, duplicate, or delete an existing durable document. A platform change requires an explicit target or a user-approved migration task.

## Backend Router

After resolving the platform, also load the matching adapter:

### Feishu / Lark → [`feishu-doc-workflow`](../feishu-doc-workflow/SKILL.md)

- Wiki resolution, fetch-before-write, narrow block edits, native images/captions/formulas/whiteboards, hierarchy preservation, and fetch-after-write verification.
- Use `lark-whiteboard` only when an editable Feishu whiteboard or mind map is required.
- New `deep dive` work is not routed to Feishu; use Notion as the durable target. This route remains for non-deep-dive Feishu documents and explicit legacy repairs.

### Notion → [`notion-doc-workflow`](../notion-doc-workflow/SKILL.md)

- Search/fetch the destination before updating. Resolve the exact parent page, database, or data source and inspect required properties before creating records.
- Prefer native Notion headings, callouts, equations, image captions, tables, page links, relations, and database properties.
- Do not paste Obsidian frontmatter, Obsidian callout fences, Feishu block artifacts, or absolute vault paths into reader-facing Notion content.
- If Notion tools are unavailable, report that Notion must be connected. Do not claim that a page was written and do not silently redirect to Feishu or Obsidian.

### Obsidian / Markdown → [`obsidian-doc-workflow`](../obsidian-doc-workflow/SKILL.md)

- Inspect the target folder, neighboring notes, frontmatter schema, attachment convention, and link style before editing.
- Use YAML frontmatter, `> [!type]` callouts, `[[wikilinks]]`, relative assets, and `$...$` / `$$...$$` as required by the vault.
- Also use [`llm-wiki`](../llm-wiki-skill/SKILL.md) when the task includes wiki ingestion, provenance, atomic notes, indexes, or Research-Wiki placement. Format/write verification still belongs to `obsidian-doc-workflow`.

## Small Platform Deltas

Assume Markdown parity first. Convert only the features that are not represented consistently:

| Small delta | Feishu / Lark | Notion | Obsidian / Markdown |
|---|---|---|---|
| Parent/child hierarchy | Wiki node and child pages | Parent page, subpages, or database relations | Folder/MOC note plus links |
| Callout | Native callout when supported | Native callout when supported | Keep `> [!type]` callout |
| Inline/display math | Map to native equation blocks without changing TeX | Map to inline/block equations | Keep `$...$` / `$$...$$` |
| Image caption | Native image caption | Native image caption | Vault convention or meaningful Markdown alt text; avoid duplicate caption paragraph |
| Author email | Ordinary visible text; do not intentionally add a link | Ordinary visible text; Notion may auto-link it automatically | Ordinary visible text |
| Resource links | Deep-dive Chinese manuscript only: visible text equals URL; otherwise use task-appropriate labels | Deep-dive Chinese manuscript only: visible text equals URL; otherwise use task-appropriate labels | Use task-appropriate labels |
| Structured metadata | Compact native text/properties | Database/page properties | YAML frontmatter |
| Paper-card metadata | One native text block with four hard-break lines | One paragraph with exactly three `<br>` hard breaks | Four physical Markdown lines |
| References | `[n]` plain text + ` \| [url](url)` (display = URL); no `1.` lists | Same semantic form in rich text; no ordered-list renumbering | Same Markdown form |
| Body citations | Number links to the same PDF URL as References | Same reader form; **write** `\[[n](pdf-url)]` (escape outer `[`) or run `prepare-notion-citation-markdown.py` then `fix-notion-citation-rich-text.py` | `[[n](pdf-url)]` |
| Dataset page | Storage paths, sample visualizations, and the split section stay visible. Use a train/val/test table, or a per-method evaluation-protocol table when the dataset has no official split. Directory tree goes in a native fold/toggle titled `数据集结构`, left collapsed. Sample figures use native images with captions | Storage paths, sample visualizations, and the split section stay visible. Use a train/val/test table, or a per-method evaluation-protocol table when the dataset has no official split. Directory tree is a toggle heading `数据集结构 {toggle="true"}`, left collapsed. Sample figures use native images with captions | Storage paths, sample visualizations, and the split section stay visible. Use a train/val/test table, or a per-method evaluation-protocol table when the dataset has no official split. Directory tree is `<details>` without `open`, titled `数据集结构`. Sample figures use vault image embeds |
| Editable tree | Native whiteboard/mind map | Page/database hierarchy or supported embed | Mermaid, Canvas, or linked outline |
| Cross-platform residue | Strip Notion `<br>` tricks and Obsidian `![[` / frontmatter fences from reader text | Strip Feishu XML/block chrome and Obsidian callout fences | Strip Feishu tokens and Notion `<br>` metadata HTML |
| Verification | Fetch Docx/wiki blocks | Re-fetch page/properties/blocks | Re-read files and validate links/assets |

Do not perform platform-specific rewrites merely for visual styling. Require semantic parity: the same Markdown body, source claims, fields, section order, captions, formulas, links, and completion status must survive; only the small deltas above may differ.

## Shared Write Workflow

1. Read the task-specific content skill and identify its non-negotiable semantic contract.
2. Resolve the target platform and exact destination. Preserve the current platform for existing documents.
3. Load the matching `*-doc-workflow` adapter.
4. Fetch or read the current document, hierarchy, properties/frontmatter, linked assets, and nearby conventions.
5. Prepare one canonical Markdown draft: title, metadata, sections, lists, tables, callouts, formulas, figures/captions, links, and child artifacts.
6. Preserve the Markdown directly where possible. Convert only unsupported callouts, captions, properties/frontmatter, hierarchy, diagrams, citation chrome, or upload references to native target primitives.
7. Make the narrowest safe update. Preserve user notes and trusted existing media unless replacement is requested.
8. Re-fetch or re-read the durable result. Run content and platform validators, then report the actual destination and any unsupported native feature.

### Imported PDF Translation Repair

When a PDF translated by `pdf2zh-next` has been manually imported into Notion or Feishu, classify it as a draft conversion and route it through the task-specific content skill's repair gate. The adapter must preserve the imported media where reliable, but repair platform representation: page title, opening links, heading hierarchy, paragraph breaks, inline/display equations, native figure captions, table layout, references, and citation URLs. For numbered paper headings, derive the native heading depth from the number (`2` → top level, `2.1` → subsection, `2.1.1` → sub-subsection) and use one punctuation convention throughout: default `2. Title` / `2.1. Subtitle`, or preserve a consistently punctuation-free source style. Manual import is a valid input path; it is not a completion signal. Verify by fetching or re-reading the durable page after repair.

For imported author metadata, write email addresses as ordinary visible text and do not intentionally add Markdown or `mailto:` links or code formatting. Notion may auto-link a bare email automatically. Only for the opening resource block of a deep-dive Chinese manuscript, omit a standalone `来源` label and make each link's visible text equal to its URL; do not apply this to English manuscripts or general research documents. For imported tables, explicitly check for garbled characters, broken rows/columns, duplicated pipe-table remnants, repeated cell fragments, and captions fused to table data; preserve one authoritative native table and add an official PDF/HTML screenshot when editable extraction is unreliable.

## Migration Rules

- **User default scope: “迁移” / “migrate” includes the specified source page and all descendant pages, recursively, even when the user supplies only the root URL.** Do not ask whether to include children. Narrow this scope only when the user explicitly says “仅此页” / “不含子页面” or specifies another boundary. This applies to migration, not ordinary page edits or repairs.
- Before writing, enumerate the actual source hierarchy through the platform's child-node/page listing, following pagination at every depth. A body-only fetch or absence of child links in the body does not prove that a page has no children. Traverse descendants, not arbitrary linked pages outside the subtree; track source node IDs to avoid duplicate traversal or shortcut cycles.
- Keep a source-to-destination page map (source ID/URL, source parent, destination ID/URL, verification status). Recreate the source parent-child structure: when asked for a new child page under a destination, place the source root there and nest its descendants beneath that new page. On retries, reuse verified mapped pages instead of creating duplicates; do not treat title alone as identity.
- Verify every migrated page against its source: body, images, captions, tables, formulas, links, and paper-card formatting where present. Preserve each page's source URL at its opening and use the page map for links between migrated pages. Reconcile the enumerated source tree with the destination tree, including parent relationships, not just page counts. Report migrated/verified counts and any excluded, inaccessible, unsupported, or failed nodes; incomplete enumeration or any unverified descendant prevents claiming the whole migration is complete.
- Treat migration as copy-and-verify by default. Do not delete the source document unless the user explicitly asks after the destination passes verification.
- Preserve source URLs, original creation context, authorship, dates, citations, captions, formulas, attachments, and child-page relationships.
- Convert platform-only constructs explicitly. Examples: Feishu whiteboard to an exported image plus editable outline for Notion/Obsidian, Notion database properties to Obsidian frontmatter, or Obsidian wikilinks to Notion page links.
- Record any lossy conversion. Do not call a migration complete when formulas, figures, captions, tables, or child documents were silently dropped.

## Acceptance Checklist

Before declaring a document complete:

- the chosen platform matches the user's target or the existing document;
- the matching `*-doc-workflow` adapter was used;
- the task-specific content contract passes without platform-specific omissions;
- title, hierarchy, metadata/properties/frontmatter, section order, links, formulas, media, and captions were verified in the durable destination;
- user-authored notes and trusted assets were preserved;
- no syntax from another platform remains as reader-facing residue;
- temporary files were cleaned only after the durable copy was verified;
- the response names the platform and actual write status instead of implying a write that did not occur.
