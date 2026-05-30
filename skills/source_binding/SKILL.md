# Source Binding Skill

## Purpose

Ensure every scientific figure can be traced back to its data, script, settings, status, and allowed use.

## Required Records

For every figure, record:

- figure ID.
- figure title.
- status: final, candidate, provisional, internal-only, invalid, or Need_Check.
- data source paths.
- original figure paths, if used.
- script paths and command.
- input config path.
- output paths.
- units.
- normalization.
- interpolation.
- smoothing.
- crop and aspect ratio decisions.
- colorbar limits.
- allowed usage.
- risk notes.

## Data Source Types

Use the same report structure for:

- CSV.
- Excel or spreadsheet exports.
- Origin or plotting project exports.
- CFD/FEA post-processing CSV.
- microscopy images with scale metadata.
- confocal or profile height data.
- manually curated data packages.

## Status Rules

- `final`: source, method, scientific meaning, and allowed use are confirmed.
- `candidate`: source-bound but still awaiting review or promotion.
- `provisional`: exploratory or interim result.
- `internal-only`: debug, benchmark, failed-case, or process-only material.
- `invalid`: known-invalid source or interpretation.
- `Need_Check`: missing or ambiguous source, unit, method, version, or meaning.

## Image Boundary

Images may be used for layout, visual reference, or source-panel composition. They must not be used as numeric data sources unless image digitization is explicitly approved and documented.

## Report Minimum

Every source binding report should include:

- Figure identity.
- Data sources.
- Data integrity checks.
- Plotting or composition method.
- Output files.
- Status and limits.
- Reviewer risks.
- Need_Check items.
