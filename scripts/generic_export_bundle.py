#!/usr/bin/env python3
"""Export publication-style figure bundles without overwriting files."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import matplotlib.pyplot as plt

try:
    from generic_versioned_output import allocate_versioned_paths, write_json_no_overwrite
except ImportError:  # pragma: no cover - supports direct path execution.
    import sys

    sys.path.append(str(Path(__file__).resolve().parent))
    from generic_versioned_output import allocate_versioned_paths, write_json_no_overwrite


def configure_publication_rcparams(dpi: int = 600) -> None:
    plt.rcParams.update(
        {
            "svg.fonttype": "none",
            "pdf.fonttype": 42,
            "savefig.dpi": dpi,
            "figure.dpi": 150,
            "font.family": "serif",
            "font.serif": ["Times New Roman", "DejaVu Serif"],
            "axes.unicode_minus": False,
        }
    )


def save_publication_bundle(
    fig,
    output_paths: dict[str, Path],
    dpi: int = 600,
    bbox_inches: str = "tight",
    pad_inches: float = 0.025,
) -> dict[str, str]:
    """Save PNG, TIFF, SVG, and PDF outputs.

    The function refuses to overwrite any target path.
    """
    for key in ("png", "tiff", "svg", "pdf"):
        if key not in output_paths:
            raise KeyError(f"missing output path for {key}")
        if Path(output_paths[key]).exists():
            raise FileExistsError(f"refusing to overwrite existing file: {output_paths[key]}")

    Path(output_paths["png"]).parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(output_paths["svg"], bbox_inches=bbox_inches, pad_inches=pad_inches)
    fig.savefig(output_paths["pdf"], bbox_inches=bbox_inches, pad_inches=pad_inches)
    fig.savefig(output_paths["png"], dpi=dpi, bbox_inches=bbox_inches, pad_inches=pad_inches)
    fig.savefig(
        output_paths["tiff"],
        dpi=dpi,
        bbox_inches=bbox_inches,
        pad_inches=pad_inches,
        pil_kwargs={"compression": "tiff_lzw"},
    )
    return {key: str(Path(value)) for key, value in output_paths.items()}


def build_placeholder_figure(title: str):
    fig, ax = plt.subplots(figsize=(4.8, 3.2))
    ax.text(0.5, 0.55, title, ha="center", va="center", fontsize=11)
    ax.text(
        0.5,
        0.42,
        "Placeholder export test",
        ha="center",
        va="center",
        fontsize=8,
        color="#555555",
    )
    ax.set_axis_off()
    return fig


def main() -> None:
    parser = argparse.ArgumentParser(
        description=(
            "Create a non-overwriting placeholder export bundle to verify export settings. "
            "Plotting scripts can also import save_publication_bundle()."
        )
    )
    parser.add_argument("--output-dir", required=True, type=Path)
    parser.add_argument("--figure-id", required=True)
    parser.add_argument("--status", default="candidate")
    parser.add_argument("--title", default="Generic figure export")
    parser.add_argument("--dpi", type=int, default=600)
    parser.add_argument("--manifest-json", type=Path)
    args = parser.parse_args()

    configure_publication_rcparams(args.dpi)
    version, stem, paths = allocate_versioned_paths(
        args.output_dir,
        args.figure_id,
        status=args.status,
        suffixes=(".png", ".tiff", ".svg", ".pdf"),
    )
    fig = build_placeholder_figure(args.title)
    outputs = save_publication_bundle(fig, paths, dpi=args.dpi)
    plt.close(fig)

    manifest = {
        "figure_id": args.figure_id,
        "status": args.status,
        "version": version,
        "stem": stem,
        "outputs": outputs,
        "note": "Placeholder export test; replace with a real plotting script for scientific output.",
    }
    if args.manifest_json:
        write_json_no_overwrite(args.manifest_json, manifest)
    print(json.dumps(manifest, indent=2))


if __name__ == "__main__":
    main()
