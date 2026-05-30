# Contour Plotting Skill

## Purpose

Generate source-bound contour, heatmap, or scatter fallback figures from tabular field data without modifying raw data or inventing missing values.

## Accepted Inputs

- CSV or JSON-like tabular data supplied through a path argument.
- Required logical fields:
  - x coordinate.
  - y coordinate.
  - scalar value.
- Optional fields:
  - case ID.
  - unit.
  - mask or status.
  - data source notes.

## Column Identification

Prefer explicit config:

```text
x_col = <X_COLUMN>
y_col = <Y_COLUMN>
value_col = <VALUE_COLUMN>
```

If auto-detection is used, require clear matches such as `x`, `y`, `value`, `z`, `field`, or a project-supplied mapping. If columns remain ambiguous, stop with `Need_Check`.

## Plot Mode Selection

- Use heatmap for complete gridded x-y-value data.
- Use triangulated contour for irregular but sufficiently dense x-y-value data.
- Use scatter fallback when triangulation is impossible or too sparse.
- Do not interpolate across missing regions unless explicitly allowed and documented.

## Colormap Selection

- Positive-only scalar field: sequential colormap.
- Signed deviation or residual with meaningful zero: diverging colormap centered at zero.
- Categorical classes: qualitative palette; do not draw a continuous colorbar unless categories are numerically meaningful.
- Avoid `jet`, `rainbow`, and `turbo`.

## Normalization

Record all normalization choices:

- none.
- min-max.
- symmetric around zero.
- log scale.
- clipped range.

If comparison between panels is implied, confirm whether shared limits are required.

## Geometry and Aspect Ratio

- Preserve physically meaningful aspect ratio when x and y share comparable units.
- Use `equal` aspect for spatial fields unless a config explicitly requests otherwise.
- Document crop, axis limit, mask, or aspect changes.

## Source Binding

Every contour output must record:

- input data path.
- coordinate columns and value column.
- variable name and unit.
- plot mode.
- colormap and normalization.
- interpolation or triangulation method.
- smoothing, if any.
- output paths.
- script path and command.
- status.

## QA

Stop rather than draw if:

- required input file is missing.
- required columns are missing.
- data are empty.
- numeric fields cannot be parsed.
- too few distinct x/y coordinates exist.
- output paths would overwrite existing files.
