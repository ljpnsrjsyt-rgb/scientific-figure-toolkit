# Figure Composition Skill

## Purpose

Compose source-bound panels into a multi-panel figure while preserving source image integrity and documenting all placements.

## Inputs

- Figure contract.
- Panel manifest mapping each panel label to a source image or source plot.
- Optional caption placeholder.
- Output directory and status.

## Panel Hierarchy

Before composing, assign every panel a role:

- Concept.
- Method.
- Structure.
- Evidence.
- Quantification.
- Mechanism.
- Validation.
- Summary.

Make the main evidence visually larger or more central than supporting panels.

## Figure Contract

The figure contract must define:

- figure ID.
- intended audience or manuscript slot.
- one-sentence claim or purpose.
- panel map.
- evidence hierarchy.
- source data needed.
- status.
- reviewer risks.

## Source Image Mapping

Every panel must have:

- panel label.
- source image path.
- source binding report or data source path.
- status.
- allowed use.
- crop/aspect handling.

Do not use unlabeled or untraceable images in a manuscript candidate.

## Layout Rules

- Keep reading order left-to-right and top-to-bottom unless the figure contract says otherwise.
- Use consistent panel labels.
- Align axes, baselines, and colorbars where comparison is implied.
- Maintain enough spacing that labels, ticks, colorbars, legends, and scale bars do not collide.
- Avoid nested decorative frames.
- Do not remove colorbars, scale bars, axes, legends, or annotations required to interpret the source panel.

## Integrity Boundaries

- Do not modify source images in place.
- Do not overwrite source figures.
- Do not crop away data-critical regions.
- Do not alter color mapping, colorbar scale, or axis range without recording the change.
- Do not digitize numeric values from images unless the user explicitly authorizes it.

## Outputs

The composition workflow should produce:

- PNG preview.
- TIFF raster bundle.
- SVG composition record where possible.
- PDF insertion copy.
- source binding report.
- composition manifest.
- QA checklist.
