#!/usr/bin/env python3
"""Entry for One Line: The Funniest Reason You Are Running Late Today."""

from pathlib import Path

# The excuse itself: one sentence, kept as a single literal so the
# output stays byte-for-byte deterministic across runs.
EXCUSE = (
    "My neighbor's 4-year-old handed me an invisible phone, "
    "put me on hold for six minutes, and I stayed because hanging up felt rude."
)
OUTPUT_PATH = Path("/output/entry.txt")


def render() -> bytes:
    """Encode the entry line with its single trailing newline."""
    return (EXCUSE + "\n").encode("utf-8")


def write_entry(path: Path = OUTPUT_PATH) -> None:
    """Write the rendered entry, creating the output directory if needed."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(render())


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
