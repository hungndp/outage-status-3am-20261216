#!/usr/bin/env python3
"""Write the 3 A.M. outage status line to the output directory."""

import os
from pathlib import Path

GATE_MIN = 1
GATE_MAX = 140

STATUS_LINE = (
    "Production is down at 3 a.m.; Maya's rollback starts in 5 minutes, "
    "so the only thing escalating tonight is her coffee order."
)


def output_path() -> Path:
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(base) / "entry.txt"


def main() -> None:
    text = STATUS_LINE
    assert GATE_MIN <= len(text) <= GATE_MAX, (
        f"status line is {len(text)} chars, gate is {GATE_MIN}-{GATE_MAX}"
    )
    assert text.strip(), "status line must not be only white space"
    assert "\n" not in text, "status line must be a single line"
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    readback = path.read_text(encoding="utf-8")
    assert readback == text, "readback does not match the status line"
    assert GATE_MIN <= len(readback) <= GATE_MAX, "readback is outside the gate"
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
