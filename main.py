#!/usr/bin/env python3
"""Write the one-line entry for 'The Fridge at Midnight' to entry.txt.

The output directory comes from the OUTPUT_DIR environment variable and
defaults to /output. The line is written atomically (temp file in the same
directory, then os.replace) so a reader never sees a partial file, and the
result is read back and compared before exiting.
"""

import os
import sys
import tempfile

LINE = (
    "I opened the fridge at midnight, ate my wife's labeled leftovers, "
    "stuck the label back on the empty container, and rehearsed my "
    "surprised face for breakfast."
)


def check_gate(line: str) -> None:
    """Fail loudly if the line ever drifts outside the bounty gate.

    Gate: 1-280 characters, exactly one sentence, printable text with no
    embedded newline, valid UTF-8 once encoded.
    """
    assert 1 <= len(line) <= 280, f"line is {len(line)} chars, gate is 1-280"
    assert line == line.strip(), "line has leading/trailing whitespace"
    assert "\n" not in line and "\r" not in line, "line contains a newline"
    assert line.isprintable(), "line contains non-printable characters"
    terminators = [ch for ch in line if ch in ".!?"]
    assert terminators == [line[-1]], "line must be exactly one sentence"
    line.encode("utf-8")  # raises if not encodable


def main() -> int:
    check_gate(LINE)
    output_dir = os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.txt")
    payload = (LINE + "\n").encode("utf-8")

    fd, tmp_path = tempfile.mkstemp(dir=output_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as handle:
            handle.write(payload)
            handle.flush()
            os.fsync(handle.fileno())
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, target)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise

    with open(target, "rb") as handle:
        written = handle.read()
    if written != payload:
        print("entry.txt read-back mismatch", file=sys.stderr)
        return 1
    # Decode the file as the grader will and re-run the gate on its content.
    check_gate(written.decode("utf-8").rstrip("\n"))
    print(f"wrote {target} ({len(LINE)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
