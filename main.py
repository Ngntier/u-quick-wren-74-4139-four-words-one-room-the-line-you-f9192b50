"""Emit one regretted line, said out loud in a crowded room."""

import os

CONTEXT = "Both grandmas filming my sister's baby-shower cake cut:"
SPEECH_PARTS = (
    '"Blue!',
    "Wait, you swore it was a girl\u2014",
    'oh no, was that meant to be secret?"',
)


def assemble_line():
    line = " ".join((CONTEXT, *SPEECH_PARTS))
    assert 1 <= len(line) <= 140, len(line)
    assert line.strip()
    assert line.count('"') == 2
    return line


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(assemble_line())


if __name__ == "__main__":
    main()
