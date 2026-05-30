#!/usr/bin/env python3
"""Generate JSON and Markdown manifests for figure output bundles."""

from __future__ import annotations

import argparse
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

try:
    from generic_versioned_output import write_json_no_overwrite, write_text_no_overwrite
except ImportError:  # pragma: no cover
    import sys

    sys.path.append(str(Path(__file__).resolve().parent))
    from generic_versioned_output import write_json_no_overwrite, write_text_no_overwrite

DEFAULT_EXTENSIONS = (".png", ".tif", ".tiff", ".svg", ".pdf", ".md", ".json", ".csv")


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def scan_files(scan_dir: Path, extensions: tuple[str, ...]) -> list[dict[str, object]]:
    scan_dir = Path(scan_dir)
    if not scan_dir.exists():
        raise FileNotFoundError(f"scan directory does not exist: {scan_dir}")
    rows: list[dict[str, object]] = []
    for path in sorted(scan_dir.rglob("*")):
        if not path.is_file():
            continue
        if path.suffix.lower() not in extensions:
            continue
        rows.append(
            {
                "path": str(path),
                "name": path.name,
                "suffix": path.suffix.lower(),
                "size_bytes": path.stat().st_size,
                "sha256": sha256_file(path),
            }
        )
    return rows


def manifest_markdown(payload: dict[str, object]) -> str:
    lines = [
        "# Figure Output Manifest",
        "",
        f"- Figure ID: `{payload['figure_id']}`",
        f"- Status: `{payload['status']}`",
        f"- Created at: `{payload['created_at']}`",
        f"- Scan directory: `{payload['scan_dir']}`",
        "",
        "| File | Type | Size bytes | SHA256 |",
        "|---|---|---:|---|",
    ]
    for item in payload["files"]:
        lines.append(
            f"| `{item['path']}` | `{item['suffix']}` | {item['size_bytes']} | `{item['sha256']}` |"
        )
    lines.append("")
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--scan-dir", required=True, type=Path)
    parser.add_argument("--figure-id", default="<FIGURE_ID>")
    parser.add_argument("--status", default="candidate")
    parser.add_argument("--manifest-json", required=True, type=Path)
    parser.add_argument("--manifest-md", type=Path)
    parser.add_argument("--extensions", nargs="+", default=list(DEFAULT_EXTENSIONS))
    args = parser.parse_args()

    extensions = tuple(ext if ext.startswith(".") else f".{ext}" for ext in args.extensions)
    files = scan_files(args.scan_dir, extensions)
    payload = {
        "figure_id": args.figure_id,
        "status": args.status,
        "created_at": datetime.now(timezone.utc).isoformat(),
        "scan_dir": str(args.scan_dir),
        "files": files,
    }
    write_json_no_overwrite(args.manifest_json, payload)
    if args.manifest_md:
        write_text_no_overwrite(args.manifest_md, manifest_markdown(payload))
    print(json.dumps({"manifest_json": str(args.manifest_json), "files": len(files)}, indent=2))


if __name__ == "__main__":
    main()
