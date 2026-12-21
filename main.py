#!/usr/bin/env python3
"""Santa's Late Delivery Excuse — a make.fun one-line entry.

The program writes one line to /output/entry.txt: the excuse Santa
gives at the door for a late Christmas delivery. The gate accepts
UTF-8 text of 1 to 140 characters, so the line is checked before
it is written, and the write is atomic so a half-written file can
never be collected.
"""

import os
import tempfile
from pathlib import Path

# Santa, frazzled and slightly sheepish: a domestic receipt, an
# 'emergency' that was not one, and the sleigh keys held hostage
# until he explained himself. That is why the parcel is late.
EXCUSE = (
    "Sorry I'm late — Mrs Claus found the receipt for my 'emergency' "
    "mince pies and confiscated the sleigh keys until I'd explained myself."
)

MIN_CHARS = 1
MAX_CHARS = 140


def validate(line: str) -> str:
    """Return the line unchanged if it passes the gate, else raise."""
    if not line.strip():
        raise ValueError("excuse is blank")
    if "\n" in line or "\r" in line:
        raise ValueError("excuse must be a single line")
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"excuse is {len(line)} chars, outside {MIN_CHARS}-{MAX_CHARS}"
        )
    line.encode("utf-8")  # the gate reads UTF-8; fail here, not there
    return line


def output_dir() -> Path:
    """The harness collects /output/entry.txt.

    Outside the sandbox /output may not be writable, so fall back
    to the current directory for a local run.
    """
    sandbox = Path("/output")
    try:
        sandbox.mkdir(parents=True, exist_ok=True)
        probe = sandbox / ".write-probe"
        probe.write_text("", encoding="utf-8")
        probe.unlink()
        return sandbox
    except OSError:
        return Path.cwd()


def write_entry(line: str, directory: Path) -> Path:
    """Write entry.txt atomically: temp file in place, then rename."""
    target = directory / "entry.txt"
    fd, tmp_name = tempfile.mkstemp(dir=directory, suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(line + "\n")
        os.replace(tmp_name, target)
    except BaseException:
        try:
            os.unlink(tmp_name)
        except OSError:
            pass
        raise
    return target


def main() -> None:
    line = validate(EXCUSE)
    path = write_entry(line, output_dir())
    # Read it back: what the judge sees is the file, not the constant.
    written = path.read_text(encoding="utf-8").rstrip("\n")
    assert written == line, "entry.txt does not match the excuse"
    assert validate(written) == written
    print(f"{written} ({len(written)} chars) -> {path}")


if __name__ == "__main__":
    main()
