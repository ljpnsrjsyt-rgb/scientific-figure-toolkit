# Examples

This directory is reserved for synthetic examples only.

The public toolkit intentionally does not include real research data, manuscript figures, simulation outputs, microscope images, or project-specific reports.

Suggested first test:

1. Create a small synthetic CSV with columns `x`, `y`, and `value`.
2. Run `scripts/generic_contour_plotter.py` with an output directory outside this repository.
3. Confirm that PNG, TIFF, SVG, PDF, a source binding report, and a manifest are generated with a versioned non-overwriting stem.
