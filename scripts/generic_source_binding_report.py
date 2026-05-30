#!/usr/bin/env python3
"""Create a generic source binding report from CLI arguments or JSON/YAML config."""

from __future__ import annotations

import argparse
import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

try:
    from generic_versioned_output import write_text_no_overwrite
except ImportError:  # pragma: no cover
    import sys

    sys.path.append(str(Path(__file__).resolve().parent))
    from generic_versioned_output import write_text_no_overwrite


def load_mapping(path: Path | None) -> dict[str, Any]:
    if path is None:
        return {}
    if not path.exists():
        raise FileNotFoundError(f"config does not exist: {path}")
    text = path.read_text(encoding="utf-8")
    if path.suffix.lower() in {".yaml", ".yml"}:
        try:
            import yaml
        except ImportError as exc:
            raise RuntimeError("PyYAML is required for YAML configs") from exc
        data = yaml.safe_load(text)
    else:
        data = json.loads(text)
    if not isinstance(data, dict):
        raise ValueError(f"config must contain an object: {path}")
    return data


def as_list(value: Any) -> list[str]:
    if value is None:
        return []
    if isinstance(value, list):
        return [str(item) for item in value]
    return [str(value)]


def report_text(payload: dict[str, Any]) -> str:
    output_lines = "\n".join(f"- {path}" for path in as_list(payload.get("outputs"))) or "- `<NONE>`"
    data_lines = "\n".join(f"- {path}" for path in as_list(payload.get("data_sources"))) or "- `<NONE>`"
    image_lines = "\n".join(f"- {path}" for path in as_list(payload.get("image_sources"))) or "- `<NONE>`"
    need_check = "\n".join(f"- {item}" for item in as_list(payload.get("need_check"))) or "- None recorded"

    return f"""# Source Binding Report

## 1. Figure Identity

- Figure ID: `{payload.get('figure_id', '<FIGURE_ID>')}`
- Figure title: `{payload.get('figure_title', '<FIGURE_TITLE>')}`
- Target use: `{payload.get('target_use', '<TARGET_USE>')}`
- Status: `{payload.get('status', 'candidate')}`
- Created at: `{payload.get('created_at')}`

## 2. Data Sources

{data_lines}

## 3. Image Sources

{image_lines}

## 4. Method

- Script: `{payload.get('script', '<SCRIPT_PATH>')}`
- Command: `{payload.get('command', '<COMMAND>')}`
- Method: `{payload.get('method', '<METHOD>')}`
- Units: `{payload.get('units', '<UNITS>')}`
- Normalization: `{payload.get('normalization', 'none')}`
- Interpolation: `{payload.get('interpolation', 'none')}`
- Smoothing: `{payload.get('smoothing', 'none')}`
- Crop/aspect ratio: `{payload.get('crop_or_aspect', 'not changed')}`

## 5. Integrity Checks

- Raw data modified: `{payload.get('raw_data_modified', 'no')}`
- Original images modified: `{payload.get('original_images_modified', 'no')}`
- External solver called: `{payload.get('external_solver_called', 'no')}`
- Image digitization used: `{payload.get('image_digitization_used', 'no')}`
- Output overwrite: `{payload.get('output_overwrite', 'no')}`

## 6. Outputs

{output_lines}

## 7. Remaining Need_Check

{need_check}
"""


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--figure-id")
    parser.add_argument("--figure-title")
    parser.add_argument("--status", default="candidate")
    parser.add_argument("--target-use")
    parser.add_argument("--data-source", action="append", dest="data_sources")
    parser.add_argument("--image-source", action="append", dest="image_sources")
    parser.add_argument("--script")
    parser.add_argument("--command")
    parser.add_argument("--method")
    parser.add_argument("--units")
    parser.add_argument("--normalization")
    parser.add_argument("--interpolation")
    parser.add_argument("--smoothing")
    parser.add_argument("--crop-or-aspect")
    parser.add_argument("--output-file", action="append", dest="outputs")
    parser.add_argument("--need-check", action="append", dest="need_check")
    args = parser.parse_args()

    payload = load_mapping(args.config)
    for key, value in vars(args).items():
        if key in {"config", "output"}:
            continue
        if value is not None:
            payload[key] = value
    payload.setdefault("created_at", datetime.now(timezone.utc).isoformat())
    write_text_no_overwrite(args.output, report_text(payload))
    print(json.dumps({"source_binding_report": str(args.output)}, indent=2))


if __name__ == "__main__":
    main()
