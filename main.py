"""The Funniest Deadline Excuse — make.fun entry.

Writes one line (at most 120 characters): the funniest excuse a human
gives for missing a deadline. Pure Python standard library only.
"""

import os

ENTRY = (
    "My cat sat on the keyboard and submitted a blank page, and my boss "
    "replied 'finally, some clarity'."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")

    # The gate: exactly one line, 1-120 characters, not only whitespace.
    assert "\n" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= 120, f"entry is {len(ENTRY)} chars, must be 1-120"
    assert ENTRY.strip(), "entry must not be only whitespace"

    # Write with world-readable mode 0644 (tempfile defaults to 0600,
    # which has failed grading before).
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.write(fd, ENTRY.encode("utf-8"))
    finally:
        os.close(fd)
    os.chmod(path, 0o644)

    # Read back and verify byte-identical content.
    with open(path, "rb") as fh:
        data = fh.read()
    assert data == ENTRY.encode("utf-8"), "written file differs from entry"
    decoded = data.decode("utf-8")
    assert len(decoded.splitlines()) == 1, "entry must be exactly one line"
    assert 1 <= len(decoded) <= 120 and decoded.strip()
    print(f"Wrote {path}: {len(decoded)} characters")
    print(f"Entry: {decoded}")


if __name__ == "__main__":
    main()
