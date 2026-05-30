# Scientific Figure Style Skill

## Purpose

Apply a restrained, source-bound scientific figure style suitable for journal figures, internal reports, and manuscript-ready export bundles.

## Core Principles

- Let color serve data structure, not decoration.
- Prefer white or near-white backgrounds.
- Use consistent fonts, line weights, panel labels, colorbars, and spacing across related figures.
- Preserve scientific meaning: do not alter data values, remove source context, hide units, or crop away required scale bars, colorbars, axes, or legends.
- Keep candidate/provisional/internal-only status visible in reports and metadata.

## Typography

- Use a small set of publication-safe fonts.
- English and numbers: Times New Roman, Arial, Helvetica, or another approved journal-safe font.
- CJK text, if required: use a consistent CJK serif or sans-serif font selected by the project.
- Keep text editable in SVG and PDF exports when possible.
- Avoid underscores in visible labels; use mathematical subscripts for physical quantities.
- Check that units are present and traceable to source data.

## Colormap Rules

- Sequential data: use perceptually smooth sequential colormaps.
- Diverging data: use a balanced diverging colormap only when a meaningful center exists.
- Qualitative data: use distinct categorical colors plus markers or line styles.
- Cyclic data: use cyclic colormaps only for phase, direction, or angular variables.
- Do not use `jet`, `rainbow`, or `turbo` as default scientific colormaps.
- Avoid high-saturation red/yellow alarm palettes unless the variable is explicitly a threshold or hazard map.
- Avoid black-background field maps unless the source modality requires it and the report records why.

## Colorbar Rules

- Every scalar field needs a clear colorbar label and unit, or a `Need_Unit_Check` status.
- Colorbars should be narrow, readable, and visually secondary to the data panel.
- Use a shared colorbar only when panels represent the same variable, same unit, and intended direct comparison range.
- For different variables, keep style consistent but do not force a shared numeric range.
- Record normalization, clipping, limits, and unit assumptions in the plot report.

## Contour Line Rules

- Use filled contours as the primary field layer.
- Add thin, low-alpha contour lines only when they clarify gradients.
- Avoid dense black contour lines that obscure the field.
- Record interpolation, triangulation, smoothing, and aspect ratio decisions.

## Export Rules

- Standard bundle: PNG, TIFF, SVG, PDF.
- Recommended raster resolution: 600 dpi for publication candidates.
- SVG text should remain editable, for example `svg.fonttype = "none"`.
- PDF text should remain editable when possible, for example `pdf.fonttype = 42`.
- Do not overwrite existing outputs; allocate a versioned stem.
- Write a manifest and source binding report with every candidate bundle.

## QA Gate

Before releasing a figure, confirm:

- Source data is traceable.
- Axis labels and units are present.
- Colorbar label and unit are present for scalar fields.
- Colormap type matches data type.
- No forbidden default colormap is used.
- SVG/PDF text remains editable where possible.
- All requested export formats exist.
- Status is accurate.
- Candidate/provisional/internal-only outputs are not labeled final.
