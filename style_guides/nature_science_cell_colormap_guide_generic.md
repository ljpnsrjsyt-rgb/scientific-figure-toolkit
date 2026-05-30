# Nature / Science / Cell Colormap Guide, Generic

## Principle

Top-journal-style scientific color is restrained, interpretable, and traceable. The color scale must follow the data type and must not invent visual boundaries.

## Data Type to Colormap

| Data type | Recommended colormap family | Notes |
|---|---|---|
| Positive continuous scalar | Sequential | Use monotonic brightness and moderate saturation. |
| Signed deviation with meaningful zero | Diverging | Center at zero or another documented reference. |
| Difference or residual | Diverging | Keep both sides visually balanced. |
| Category or sample class | Qualitative | Pair with marker or line style; avoid implying order. |
| Phase or angle | Cyclic | Use only for circular variables. |
| Threshold or risk map | Sequential plus contour/outline | Do not rely on alarm colors alone. |

## Forbidden Defaults

Avoid these as default scientific figure colormaps:

```text
jet
rainbow
turbo
```

They can create false visual gradients because hue and brightness change unevenly.

## Sequential Field Guidance

- Low values: light, low-saturation color.
- Middle values: readable middle tone.
- High values: deeper but not black or neon.
- Use a colorbar with variable name and unit.

## Diverging Field Guidance

- Use only when there is a physical or statistical center.
- Record the center value.
- Use symmetric limits when direct positive/negative comparison is intended.
- Do not use diverging colormaps for positive-only magnitudes.

## Colorbar Guidance

- Narrow, readable, and secondary to the main data panel.
- Consistent font and tick style across panels.
- Shared range only when data are directly comparable.
- Record clipping, normalization, and unit assumptions.

## Contour Lines

- Prefer filled contour plus thin low-alpha contour lines.
- Typical contour line width: 0.2-0.4 pt.
- Use grey or muted line color, not dense black lines.
- Avoid labeling every contour unless labels are necessary and readable.

## QA

- Does the color scale match the data type?
- Does the colorbar include units?
- Are brightness changes monotonic for sequential maps?
- Is the center documented for diverging maps?
- Are forbidden default colormaps avoided?
- Are normalization and clipping documented?
