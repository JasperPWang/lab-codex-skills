# Skill Manifest

This repository is a lab **agent skill** bundle (Codex, Cursor, Antigravity, and any loader that reads `SKILL.md`). It keeps user-maintained skills and vendored/downloaded skills in one place so teammates can clone one repository and expose skills via the install / link scripts.

## Canonical Location

On the maintainer machine the working copy is:

`WorldModelVault/.tools/skills`

Agent discovery paths (`~/.codex/skills`, project `.cursor/skills`, project `.agents/skills`, etc.) should contain **symlinks** to this directory, not independent copies.

## Document Backends

Content skills are Markdown-first. Route durable writes with `research-doc-workflow`, then the matching adapter:

| Backend | Adapter |
| --- | --- |
| Feishu / Lark | `feishu-doc-workflow` |
| Notion | `notion-doc-workflow` |
| Obsidian / Markdown | `obsidian-doc-workflow` |

## User-Maintained Lab Skills

- `sivia`: pinned upstream scientific-figure workflow and CV case library, with a local runtime adapter for editable PPTX/draw.io delivery. See `sivia/SKILL.md` for provenance and runtime boundaries.

- `ai-research-workflow`
- `scientific-problem-discovery`: research direction, observation-driven questions, visual evidence and metric blind spots.
- `skill-audit`: evidence-based rule review, offline checks and controlled instruction ablations.
- `bilingual-source-archive`
- `anti-ai-slop`
- `chinese-technical-writing`
- `daily-research-review`
- `weekly-research-summary`
- `experiment-report-writing`
- `group-meeting-poster`: experiment-improvement group meetings as editable Academic Template slides by default; experiment and literature posters on explicit request.
- `feishu-doc-workflow`
- `notion-doc-workflow`
- `obsidian-doc-workflow`
- `intern-interview-intake`
- `lark-whiteboard`
- `obsidian-clipping-ai-summary`
- `paper-card-delivery`
- `paper-deep-dive`
- `paper-rag`
- `paper-to-slides-skill`
- `ppt-lecture-video`: narrated academic slide videos and audiovisual QA.
- `pdf`
- `research-doc-workflow`
- `paperdraw` — paper method diagrams, reference selection, evidence and publication-size review. Includes a [visual reference index](paperdraw/references/method-figures.md).
- `personal-design-taste`: cross-media design preferences, examples, exceptions and feedback.
- `research-video-direction`: academic demos, input visualization, synchronized wipes, animated covers and chapter templates, narration and video review.
- `web-ui-design`: task-specific web layouts, Finder-inspired mist gray and blue selection states, and selective use of glass.
- `research-atlas-site`: searchable research collections, taxonomy and public atlas websites.
- `research-viewer`: project-level experiment viewers, server-local assets, evidence contracts, and reusable onboarding.
- `survey-builder`
- `video-en-to-zh`: English-speaking YouTube / SlidesLive → local Chinese dubbing, Bilibili publication, and verified EN/ZH subtitle tracks (runtime on GPU hosts with `VideoEng2Ch`).

## Vendored Or Downloaded Skills

Academic Research Skills:

- `academic-research-suite`
- `academic-research-skills`
- `academic-paper`
- `academic-paper-reviewer`
- `academic-pipeline`
- `deep-research`

PaperSpine:

- `paper-spine`
- `paper-spine-audit`
- `paper-spine-build`
- `paper-spine-citation`
- `paper-spine-humanize`
- `paper-spine-intake`
- `paper-spine-latex`
- `paper-spine-research`
- `paper-spine-rewrite`
- `paper-spine-translate`
- `paper-spine-ui`
- `paper-spine-update`

Nature-style academic workflows:

- `nature-academic-search`
- `nature-citation`
- `nature-data`
- `nature-figure`
- `nature-paper-to-patent`
- `nature-paper2ppt`
- `nature-polishing`
- `nature-reader`
- `nature-response`
- `nature-reviewer`
- `nature-skills`
- `nature-writing`

Other research/workflow skills:

- `cite-verify`
- `drawio`
- `drawio-diagram-builder`
- `drawio-skill`
- `feynman-learning`
- `grant-writer`
- `latex-writer`
- `llm-wiki-skill`
- `repro-pack`
- `research-dev-standards`
- `stats-sanity`

## Compatibility Aliases

The install / link scripts create these aliases in each discovery root:

- `feishu-cli` -> `feishu-doc-workflow`
- `llm-wiki` -> `llm-wiki-skill`
- `paper-to-slides` -> `paper-to-slides-skill`

## Excluded From Publication

Hidden migration archives are kept locally for recovery but excluded from Git:

- `.machine-local-archives/`
- `.archive-before-consolidation-*/`
- `.archive-before-vault-consolidation-*/`
- `.archive-before-vault-link-*/`
