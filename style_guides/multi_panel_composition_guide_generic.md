# Multi-Panel Composition Guide, Generic

## Goal

A multi-panel scientific figure should compress an evidence chain into a readable layout. Panels are not decorative tiles; each panel must play a defined role.

## Panel Roles

Use one primary role per panel:

- Concept.
- Method.
- Structure.
- Evidence.
- Quantification.
- Mechanism.
- Validation.
- Summary.

## Common Layouts

| Layout | Best for |
|---|---|
| 2 x 2 | Four comparable panels or one method plus three evidence panels. |
| 2 x 3 | Six-panel evidence chain. |
| 3 x 2 | Vertical process or mechanism sequence. |
| Left hero plus right details | One dominant overview and smaller supporting panels. |
| Top workflow plus bottom evidence | Concept/method above, evidence/quantification below. |

## Reading Order

- Default: left-to-right, top-to-bottom.
- Use arrows only when they clarify a process.
- Panel labels must follow the reading order.

## Visual Hierarchy

- Main evidence should be larger or visually central.
- Supporting panels should not overpower the main evidence.
- Quantitative panels should have clear axes and units.
- Image panels must preserve scale bars and data-critical annotations.

## Source Mapping

Every panel must map to a source:

| Panel | Source | Status | Required visible elements |
|---|---|---|---|
| a | `<SOURCE_IMAGE_OR_DATA>` | `<STATUS>` | `<REQUIRED_ELEMENTS>` |

## Integrity Rules

- Do not overwrite or edit source images.
- Do not remove axes, colorbars, legends, scale bars, or required annotations.
- Do not crop away scientific context.
- Record all crop, scaling, and placement decisions.

## QA

- Can the caption explain the figure panel-by-panel?
- Does each panel answer a clear question?
- Is the evidence hierarchy visible?
- Are comparable axes, colorbars, and units aligned?
- Are all source panels traceable?
