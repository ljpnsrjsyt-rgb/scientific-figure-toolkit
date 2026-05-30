# Figure Revision Skill

## Purpose

Handle reviewer or supervisor figure revision requests without overwriting old outputs, losing source traceability, or confusing candidate status with final status.

## Inputs

- Review comments.
- Previous figure bundle.
- Previous source binding report.
- Current source data or source panel manifest.
- Figure contract.
- Output directory.

## Workflow

1. Parse each review comment into a concrete requested change.
2. Map the change to affected panels, source images, scripts, or style settings.
3. Decide whether the change is safe, blocked, or requires `Need_Check`.
4. Generate a new versioned output bundle.
5. Preserve old outputs unchanged.
6. Write a revision report linking old and new outputs.
7. Update source binding only for the new version.

## Revision Categories

- Style-only: font, label, spacing, line width, export format.
- Layout-only: panel order, spacing, label placement, caption placeholder.
- Source replacement: replace a panel with a newer source-bound image.
- Data update: redraw from a changed source data file.
- Interpretation-sensitive: status, conclusion, threshold, or physical meaning.

## Need_Check Triggers

Mark `Need_Check` when:

- review comment asks for a scientific conclusion change.
- source data version is ambiguous.
- requested axis or colorbar change may alter interpretation.
- source image lacks source binding.
- requested crop may remove scale bar, colorbar, axes, or critical data.
- reviewer asks to infer numeric values from an image.

## Output Requirements

- New versioned export bundle.
- Revision report.
- Updated source binding report.
- Updated manifest.
- QA checklist.

Never overwrite or relabel the previous figure bundle.
