#!/usr/bin/env python3
"""Allocate non-overwriting, versioned output paths for figure bundles."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

DEFAULT_SUFFIXES = (".png", ".tiff", ".svg", ".pdf")
SAFE_NAME_RE = re.compile(r"[^A-Za-z0-9_.-]+")


def safe_name(value: str) -> str:
    """Return a filesystem-safe stem component."""
    cleaned = SAFE_NAME_RE.sub("_", value.strip())
    cleaned = cleaned.strip("._-")
    if not cleaned:
        raise ValueError("name component is empty after sanitization")
    return cleaned


def normalize_suffixes(values: list[str] | tuple[str, ...]) -> tuple[str, ...]:
    suffixes: list[str] = []
    for value in values:
        suffix = value if value.startswith(".") else f".{value}"
        if suffix not in suffixes:
            suffixes.append(suffix)
    if not suffixes:
        raise ValueError("at least one suffix is required")
    return tuple(suffixes)


def candidate_stem(base_name: str, status: str, version: int) -> str:
    return f"{safe_name(base_name)}_{safe_name(status)}_v{version}"


def allocate_versioned_paths(
    output_dir: Path,
    base_name: str,
    status: str = "candidate",
    suffixes: tuple[str, ...] = DEFAULT_SUFFIXES,
    first_version: int = 1,
    max_version: int = 999,
) -> tuple[int, str, dict[str, Path]]:
    """Find the first unused bundle stem.

    A version is free only when all requested target paths do not exist.
    """
    output_dir = Path(output_dir)
    suffixes = normalize_suffixes(suffixes)
    for version in range(first_version, max_version + 1):
        stem = candidate_stem(base_name, status, version)
        paths = {suffix.lstrip("."): output_dir / f"{stem}{suffix}" for suffix in suffixes}
        if not any(path.exists() for path in paths.values()):
            return version, stem, paths
    raise FileExistsError(
        f"could not allocate a free version for {base_name!r} in {output_dir}"
    )


def assert_inputs_exist(paths: list[Path]) -> None:
    missing = [str(path) for path in paths if not Path(path).exists()]
    if missing:
        raise FileNotFoundError("missing required input(s): " + ", ".join(missing))


def write_text_no_overwrite(path: Path, text: str) -> None:
    path = Path(path)
    if path.exists():
        raise FileExistsError(f"refusing to overwrite existing file: {path}")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def write_json_no_overwrite(path: Path, payload: dict) -> None:
    write_text_no_overwrite(path, json.dumps(payload, indent=2, ensure_ascii=False) + "\n")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", required=True, type=Path)
    parser.add_argument("--base-name", required=True)
    parser.add_argument("--status", default="candidate")
    parser.add_argument("--suffixes", nargs="+", default=list(DEFAULT_SUFFIXES))
    parser.add_argument("--first-version", type=int, default=1)
    parser.add_argument("--max-version", type=int, default=999)
    args = parser.parse_args()

    version, stem, paths = allocate_versioned_paths(
        output_dir=args.output_dir,
        base_name=args.base_name,
        status=args.status,
        suffixes=normalize_suffixes(args.suffixes),
        first_version=args.first_version,
        max_version=args.max_version,
    )

    print(
        json.dumps(
            {
                "version": version,
                "stem": stem,
                "paths": {key: str(path) for key, path in paths.items()},
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
