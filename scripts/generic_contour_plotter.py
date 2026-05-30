#!/usr/bin/env python3
"""Generic source-bound contour, heatmap, and scatter fallback plotter."""

from __future__ import annotations

import argparse
import json
from datetime import datetime, timezone
from pathlib import Path

import matplotlib.pyplot as plt
import matplotlib.tri as mtri
import numpy as np
import pandas as pd
from matplotlib.colors import LogNorm, Normalize, TwoSlopeNorm

try:
    from generic_export_bundle import configure_publication_rcparams, save_publication_bundle
    from generic_versioned_output import allocate_versioned_paths, write_json_no_overwrite, write_text_no_overwrite
except ImportError:  # pragma: no cover
    import sys

    sys.path.append(str(Path(__file__).resolve().parent))
    from generic_export_bundle import configure_publication_rcparams, save_publication_bundle
    from generic_versioned_output import allocate_versioned_paths, write_json_no_overwrite, write_text_no_overwrite


FORBIDDEN_CMAPS = {"jet", "rainbow", "turbo"}


def load_csv(path: Path) -> pd.DataFrame:
    if not path.exists():
        raise FileNotFoundError(f"input CSV does not exist: {path}")
    df = pd.read_csv(path)
    if df.empty:
        raise ValueError(f"input CSV is empty: {path}")
    return df


def infer_column(columns: list[str], candidates: tuple[str, ...], label: str) -> str:
    lowered = {str(col).lower(): str(col) for col in columns}
    for candidate in candidates:
        if candidate.lower() in lowered:
            return lowered[candidate.lower()]
    raise ValueError(
        f"could not infer {label} column; provide --{label.replace('_', '-')}-col"
    )


def resolve_columns(df: pd.DataFrame, x_col: str | None, y_col: str | None, value_col: str | None) -> tuple[str, str, str]:
    columns = [str(col) for col in df.columns]
    x_col = x_col or infer_column(columns, ("x", "x_coord", "x_coordinate"), "x")
    y_col = y_col or infer_column(columns, ("y", "y_coord", "y_coordinate"), "y")
    value_col = value_col or infer_column(columns, ("value", "z", "field", "scalar"), "value")
    for col in (x_col, y_col, value_col):
        if col not in df.columns:
            raise ValueError(f"required column not found: {col}")
    return x_col, y_col, value_col


def numeric_frame(df: pd.DataFrame, columns: tuple[str, str, str]) -> pd.DataFrame:
    out = df.loc[:, list(columns)].copy()
    for col in columns:
        out[col] = pd.to_numeric(out[col], errors="coerce")
    before = len(out)
    out = out.dropna(subset=list(columns))
    if out.empty:
        raise ValueError("no numeric rows remain after parsing x, y, and value")
    if len(out) < before:
        print(f"[WARN] dropped {before - len(out)} rows with nonnumeric or missing fields")
    duplicate_count = int(out.duplicated(subset=[columns[0], columns[1]]).sum())
    if duplicate_count:
        raise ValueError(f"duplicate x-y coordinate rows found: {duplicate_count}")
    return out


def infer_data_kind(values: pd.Series) -> str:
    vmin = float(values.min())
    vmax = float(values.max())
    if vmin < 0 < vmax:
        return "signed"
    return "positive"


def choose_cmap(data_kind: str, requested: str | None) -> str:
    if requested:
        if requested.lower() in FORBIDDEN_CMAPS:
            raise ValueError(f"forbidden default scientific colormap requested: {requested}")
        return requested
    if data_kind == "signed":
        return "coolwarm"
    if data_kind == "categorical":
        return "tab10"
    return "viridis"


def build_norm(values: pd.Series, mode: str):
    vmin = float(values.min())
    vmax = float(values.max())
    if mode == "none":
        return None
    if mode == "minmax":
        return Normalize(vmin=vmin, vmax=vmax)
    if mode == "symmetric":
        bound = max(abs(vmin), abs(vmax))
        if bound == 0:
            return Normalize(vmin=0, vmax=1)
        return TwoSlopeNorm(vmin=-bound, vcenter=0, vmax=bound)
    if mode == "log10":
        if vmin <= 0:
            raise ValueError("log10 normalization requires all values to be positive")
        return LogNorm(vmin=vmin, vmax=vmax)
    raise ValueError(f"unsupported normalization: {mode}")


def is_complete_grid(df: pd.DataFrame, x_col: str, y_col: str) -> bool:
    return len(df) == df[x_col].nunique() * df[y_col].nunique()


def draw_field(ax, df: pd.DataFrame, args, x_col: str, y_col: str, value_col: str, cmap: str, norm):
    x = df[x_col].to_numpy()
    y = df[y_col].to_numpy()
    z = df[value_col].to_numpy()
    mode = args.mode
    if mode == "auto":
        mode = "grid" if is_complete_grid(df, x_col, y_col) else "tri"

    if mode == "grid":
        if not is_complete_grid(df, x_col, y_col):
            raise ValueError("grid mode requires a complete x-y grid")
        pivot = df.pivot(index=y_col, columns=x_col, values=value_col).sort_index(axis=0).sort_index(axis=1)
        X, Y = np.meshgrid(pivot.columns.to_numpy(dtype=float), pivot.index.to_numpy(dtype=float))
        Z = pivot.to_numpy(dtype=float)
        if args.heatmap:
            artist = ax.imshow(
                Z,
                origin="lower",
                aspect=args.aspect,
                extent=[float(X.min()), float(X.max()), float(Y.min()), float(Y.max())],
                cmap=cmap,
                norm=norm,
            )
        else:
            artist = ax.contourf(X, Y, Z, levels=args.levels, cmap=cmap, norm=norm)
            if args.contour_lines:
                ax.contour(X, Y, Z, levels=args.line_levels, colors="#555555", linewidths=0.35, alpha=0.55)
        return artist, mode

    if mode == "tri":
        if len(df) < 3 or df[x_col].nunique() < 2 or df[y_col].nunique() < 2:
            print("[WARN] too few distinct coordinates for triangulation; using scatter fallback")
            mode = "scatter"
        else:
            triangulation = mtri.Triangulation(x, y)
            artist = ax.tricontourf(triangulation, z, levels=args.levels, cmap=cmap, norm=norm)
            if args.contour_lines:
                ax.tricontour(triangulation, z, levels=args.line_levels, colors="#555555", linewidths=0.35, alpha=0.55)
            return artist, mode

    if mode == "scatter":
        artist = ax.scatter(x, y, c=z, s=args.scatter_size, cmap=cmap, norm=norm, edgecolors="none")
        return artist, mode

    raise ValueError(f"unsupported mode: {mode}")


def source_binding_text(args, paths: dict[str, Path], metadata: dict[str, object]) -> str:
    outputs = "\n".join(f"- {key.upper()}: `{path}`" for key, path in paths.items())
    return f"""# Source Binding Report

## 1. Figure Identity

- Figure ID: `{args.figure_id}`
- Figure title: `{args.title}`
- Status: `{args.status}`
- Created at: `{metadata['created_at']}`

## 2. Data Sources

- Input CSV: `{args.input_csv}`
- x column: `{metadata['x_col']}`
- y column: `{metadata['y_col']}`
- value column: `{metadata['value_col']}`
- Units: `{args.units}`

## 3. Data Integrity

- Rows used: `{metadata['rows_used']}`
- Raw data modified: `no`
- Image digitization used: `no`
- External solver called: `no`

## 4. Plotting Method

- Script: `{Path(__file__).name}`
- Plot mode: `{metadata['plot_mode']}`
- Colormap: `{metadata['cmap']}`
- Data kind: `{metadata['data_kind']}`
- Normalization: `{args.normalize}`
- Interpolation: `{metadata['plot_mode']}`
- Smoothing: `none`
- Aspect ratio: `{args.aspect}`

## 5. Output Files

{outputs}

## 6. Status and Limits

- Recommended status: `{args.status}`
- Remaining Need_Check: `{args.need_check or 'None recorded'}`
"""


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input-csv", required=True, type=Path)
    parser.add_argument("--output-dir", required=True, type=Path)
    parser.add_argument("--figure-id", required=True)
    parser.add_argument("--status", default="candidate")
    parser.add_argument("--title", default="Generic contour figure")
    parser.add_argument("--x-col")
    parser.add_argument("--y-col")
    parser.add_argument("--value-col")
    parser.add_argument("--units", default="<UNITS>")
    parser.add_argument("--mode", choices=["auto", "grid", "tri", "scatter"], default="auto")
    parser.add_argument("--heatmap", action="store_true")
    parser.add_argument("--data-kind", choices=["auto", "positive", "signed", "categorical"], default="auto")
    parser.add_argument("--cmap")
    parser.add_argument("--normalize", choices=["none", "minmax", "symmetric", "log10"], default="none")
    parser.add_argument("--levels", type=int, default=40)
    parser.add_argument("--line-levels", type=int, default=10)
    parser.add_argument("--contour-lines", action=argparse.BooleanOptionalAction, default=True)
    parser.add_argument("--aspect", choices=["equal", "auto"], default="equal")
    parser.add_argument("--scatter-size", type=float, default=16)
    parser.add_argument("--dpi", type=int, default=600)
    parser.add_argument("--need-check")
    args = parser.parse_args()

    configure_publication_rcparams(args.dpi)
    df = load_csv(args.input_csv)
    x_col, y_col, value_col = resolve_columns(df, args.x_col, args.y_col, args.value_col)
    field = numeric_frame(df, (x_col, y_col, value_col))
    data_kind = infer_data_kind(field[value_col]) if args.data_kind == "auto" else args.data_kind
    cmap = choose_cmap(data_kind, args.cmap)
    norm = build_norm(field[value_col], args.normalize)

    version, stem, paths = allocate_versioned_paths(
        args.output_dir,
        args.figure_id,
        status=args.status,
        suffixes=(".png", ".tiff", ".svg", ".pdf"),
    )
    report_path = args.output_dir / f"{stem}_source_binding.md"
    manifest_path = args.output_dir / f"{stem}_manifest.json"
    if report_path.exists() or manifest_path.exists():
        raise FileExistsError("refusing to overwrite report or manifest for allocated stem")

    fig, ax = plt.subplots(figsize=(4.8, 3.6))
    artist, plot_mode = draw_field(ax, field, args, x_col, y_col, value_col, cmap, norm)
    cbar = fig.colorbar(artist, ax=ax, pad=0.03, fraction=0.046)
    cbar.set_label(args.units if args.units != "<UNITS>" else value_col)
    ax.set_xlabel(x_col)
    ax.set_ylabel(y_col)
    ax.set_aspect(args.aspect)
    ax.set_title(args.title, fontsize=9)
    fig.tight_layout()
    outputs = save_publication_bundle(fig, paths, dpi=args.dpi)
    plt.close(fig)

    metadata = {
        "created_at": datetime.now(timezone.utc).isoformat(),
        "figure_id": args.figure_id,
        "status": args.status,
        "version": version,
        "stem": stem,
        "input_csv": str(args.input_csv),
        "x_col": x_col,
        "y_col": y_col,
        "value_col": value_col,
        "rows_used": int(len(field)),
        "plot_mode": plot_mode,
        "data_kind": data_kind,
        "cmap": cmap,
        "normalization": args.normalize,
        "outputs": outputs,
        "source_binding_report": str(report_path),
    }
    write_text_no_overwrite(report_path, source_binding_text(args, paths, metadata))
    write_json_no_overwrite(manifest_path, metadata)
    print(json.dumps({"outputs": outputs, "source_binding": str(report_path), "manifest": str(manifest_path)}, indent=2))


if __name__ == "__main__":
    main()
