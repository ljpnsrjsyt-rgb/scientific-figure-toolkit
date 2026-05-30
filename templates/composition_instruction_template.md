# Composition Instruction Template

## Figure

- Figure ID: `<FIGURE_ID>`
- Output directory: `<OUTPUT_EXPORT_DIR>`
- Status: `<STATUS>`
- Target layout: `<LAYOUT>`

## Panel Manifest

| Panel | Source image | Role | Required visible elements | Status |
|---|---|---|---|---|
| a | `<SOURCE_IMAGE>` | `<ROLE>` | colorbar / scale bar / axes / legend / label | `<STATUS>` |

## Layout Instructions

- Reading order: left-to-right, top-to-bottom unless specified.
- Panel labels: `<LABEL_STYLE>`
- Main evidence panel: `<HERO_PANEL>`
- Shared axis or colorbar requirements: `<SHARED_SCALE_RULES>`
- Spacing constraints: `<SPACING_RULES>`
- Caption placeholder: `<CAPTION_PLACEHOLDER>`

## Integrity Rules

- Do not modify source images in place.
- Do not remove colorbars, scale bars, axes, or legends required for interpretation.
- Do not crop critical data regions.
- Do not overwrite old composition outputs.
- Record all panel placements in a manifest.
