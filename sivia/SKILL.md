---
name: sivia
description: Design computer-vision paper overviews and method illustrations from real, computed or rendered assets, consulting the user's collected original papers first. Use Sivia for layout, review, editable PPTX or draw.io reconstruction, and scoped revisions.
---

# Sivia Integration

## Local scientific figure rules

Apply the [shared asset rules](../research-dev-standards/references/scientific-figure-assets.md) **before** any upstream workflow, including direct module calls. 能通过真实数据、真实模型、数学计算或图形学渲染获得的科研素材，优先通过这些方式制作，不使用生成式 AI 替代。 This includes drafts, conceptual diagrams, insets and revisions, not just experimental results.

Use [PaperDraw](../paperdraw/SKILL.md) for reference selection unless already done. Open the user's specified or personally collected [original paper figures](../paperdraw/references/method-figures.md) first. Look for other original papers before reaching for Sivia pairs. Use conceptual redraws only to fill a structural gap, not as default colors, typography, rendered assets or evidence.

For scientific content, replace upstream ImageGen-first, prompt-length and image-generation steps with a panel plan, source exports or actual computations/renders, vector composition and inspection of the exported preview. A bitmap request specifies a file format, not a synthesis method. Check each panel against its source and record how to regenerate it. Missing assets stay explicitly missing, never synthesized. Only isolated, non-evidential abstract artwork outside the scope of those techniques is eligible for image generation.

This entrypoint packages Sivia with its original relative directory structure.
Read [the upstream workflow](upstream/docs/workflow.md), then load only the
relevant module below. Relative paths inside upstream files resolve against
those files. References to `$design-scientific-figure` and other Sivia skills
mean the corresponding bundled module, not a separately installed skill.

## Routing

- New paper overview or method illustration: [design](upstream/skills/design-scientific-figure/SKILL.md).
- Existing figure reconstruction: [recreate](upstream/skills/recreate-scientific-figure/SKILL.md).
- Editable PPTX: [PowerPoint](upstream/skills/edit-powerpoint-live/SKILL.md).
- Editable draw.io: [draw.io](upstream/skills/recreate-scientific-figure-in-drawio/SKILL.md).
- Visual review: [audit](upstream/skills/audit-scientific-figure/SKILL.md).
- Scoped corrections: [correct](upstream/skills/correct-scientific-figure/SKILL.md).
- Optional structure references: [case library](upstream/knowledge-base/README.md). Match scientific relationships, not just topic; never copy another method's topology.

## Local Runtime Adaptation

For new or revised research colors, read the shared
[four-scheme color standard](../research-dev-standards/references/research-color-standard.md)
and its JSON palette. The reference families are CHOIS (multi-person identity only), Terra, Any4D
and Gaussian Garments. Select paper and grant colors by figure purpose, without a universal default. For empirical panels use the shared
[representation-specific rules](../research-dev-standards/references/research-representation-colors.md):
depth, normals, points, meshes, segmentation, flow/tracks and charts have
separate encodings. SeeClear Depth is an independent LUT. The preferred Any4D
teaser depicts 3D tracks, not 2D UV flow; the public track function is verified,
but the exact teaser export pipeline and dedicated UV colorwheel are not.
Do not substitute RAFT or transfer 3D-arrow S/V formulas to tracks.
Do not recolor evidence to match a diagram. CHOIS
contrast is a local sub-profile, not a fifth scheme. Preserve explicit project
styles and record provenance/opacity; do not replace empirical image colors.

For teaser and pipeline-overview styling, consult the user-approved
[Any4D visual reference](references/any4d/style-reference.md) and inspect its
two local original figures. Use it when its result-led teaser or layered,
pastel architecture matches the communication task. This is a preferred
visual example, not a universal topology or default palette requirement. The case
is maintained outside the upstream snapshot.

This is a vendored skill installation, not activation of Sivia's plugin MCP
servers. Discover available tools before choosing a construction route.
Never assume `powerpoint_*` or `drawio_live_*` tools are registered.
For standalone
PPTX use the installed presentations skill and its actual-file renderer;
for draw.io use the installed drawio-diagram-builder. Load the upstream
module for design and review requirements, adapting unavailable tool names
to those real backends. Live PowerPoint editing is a separate capability;
do not represent standalone file construction as live editing.

Follow the user's requested deliverable and existing authorization. Image-only
requests end with the image; an explicit editable-delivery request already
authorizes reconstruction. Do not insert repeated approval gates solely
because an upstream default expects separate turns.

Keep empirical images and values from real outputs. Generated illustrations
must not replace measured depth, segmentation, video predictions, attention,
or reconstruction results. For those panels load
[CV qualitative guidance](../nature-figure/references/cv-qualitative.md).
Use nature-figure for numerical plots and CV result plates rather than
the image-generation route.

During revisions, preserve approved regions and stable object IDs. Change
only requested objects and dependent connectors, then render the saved file
and check both modified and preserved regions. Keep labels/arrows editable;
declare which complex assets remain raster.

## Provenance

Upstream: https://github.com/exsinger-hub/Sivia

Pinned commit: `5406fe151fa3052e9fe9856ea923a66f56fdb593` (version 1.1.3).
The original MIT license is in [upstream/LICENSE](upstream/LICENSE).
The vendored scientific figure skill entrypoints carry local asset and reference
rules. Preserve these overrides when refreshing upstream; verify direct design,
reconstruction and review routes as well as this adapter.
