# Scientific Figure Typography and Export Guide

## Typography

- Use consistent font families across related figures.
- Keep figure text small but readable.
- Avoid decorative fonts.
- Use mathematical notation for physical variables.
- Avoid visible underscores in labels.
- Keep labels outside dense data regions when possible.

## Suggested Size Ranges

| Element | Typical size |
|---|---|
| Panel label | 8-12 pt |
| Axis label | 7-9 pt |
| Tick label | 6-8 pt |
| Legend text | 6-8 pt |
| Colorbar label | 6-8 pt |
| Annotation | 6-8 pt |

Adjust for final figure dimensions and journal requirements.

## Line and Marker Style

- Use moderate line widths.
- Avoid excessive marker density.
- Pair color with marker or line style for accessibility.
- Use low-saturation colors for non-highlighted series.

## Export Bundle

Standard outputs:

```text
<FIGURE_ID>_<STATUS>_v<N>.png
<FIGURE_ID>_<STATUS>_v<N>.tiff
<FIGURE_ID>_<STATUS>_v<N>.svg
<FIGURE_ID>_<STATUS>_v<N>.pdf
```

Recommended settings:

```python
plt.rcParams.update({
    "svg.fonttype": "none",
    "pdf.fonttype": 42,
    "savefig.dpi": 600,
    "figure.dpi": 150,
})
```

## Non-Overwrite Policy

- A version is available only if all target output files are unused.
- If any file exists, increment the version number.
- Never silently overwrite old exports or reports.

## Manifest

Each bundle should include a manifest with:

- created time.
- command.
- input files.
- output files.
- script path.
- status.
- checksums.
- linked reports.
