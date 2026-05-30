# Export and Manifest Skill

## Purpose

Create publication-style export bundles and machine-readable manifests without overwriting existing outputs.

## Standard Bundle

Each figure candidate should export:

- `.png` preview.
- `.tiff` high-quality raster.
- `.svg` editable vector or composition record when possible.
- `.pdf` insertion copy.
- `.md` source binding report.
- `.json` or `.csv` manifest.

## Versioning

- Allocate a new stem such as `<FIGURE_ID>_candidate_v1`.
- If any target path already exists, increment to `_v2`, `_v3`, and so on.
- Treat the whole bundle atomically: a version is free only when all target paths are unused.
- Stop if a free version cannot be allocated.

## Manifest Fields

Recommended fields:

- figure_id.
- status.
- created_at.
- script.
- command.
- inputs.
- outputs.
- sha256 checksums.
- source_binding_report.
- plot_report.
- qa_checklist.
- notes.

## Safety Rules

- Default behavior is no overwrite.
- Use explicit CLI arguments or config paths; do not hard-code project paths.
- Missing input means stop and report.
- Manifest generation must not modify source data or source images.
