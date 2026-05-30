# Figure QA Checklist

## Source and Status

- [ ] Figure contract exists.
- [ ] Source binding report exists.
- [ ] Status is final / candidate / provisional / internal-only / invalid / Need_Check.
- [ ] Candidate/provisional/internal-only output is not mislabeled final.
- [ ] Allowed use is recorded.
- [ ] Remaining Need_Check items are visible.

## Data Integrity

- [ ] Input data path exists.
- [ ] Required fields are present.
- [ ] Units are confirmed.
- [ ] Raw data were not modified.
- [ ] Original images were not modified.
- [ ] Image digitization was not used unless explicitly allowed.
- [ ] Filtering, normalization, interpolation, smoothing, and crop/aspect decisions are documented.

## Visual Integrity

- [ ] Axes are labeled.
- [ ] Units are visible where required.
- [ ] Colorbar is labeled for scalar fields.
- [ ] Scale bar is preserved for microscopy or image panels.
- [ ] Legends and panel labels are readable.
- [ ] Colormap type matches data type.
- [ ] `jet`, `rainbow`, and `turbo` are not used as defaults.
- [ ] Multi-panel spacing avoids label, tick, legend, and colorbar collisions.

## Export Bundle

- [ ] PNG exported.
- [ ] TIFF exported.
- [ ] SVG exported.
- [ ] PDF exported.
- [ ] SVG text remains editable where possible.
- [ ] PDF text remains editable where possible.
- [ ] Manifest generated.
- [ ] Existing files were not overwritten.
