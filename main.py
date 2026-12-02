"""Drama Queen Houseplant — one-line complaint from a neglected houseplant.

The program writes a single dramatic, funny line in the voice of a
houseplant nobody has watered to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).

The line: the plant watched its owner water the fake plant yesterday
while leaving the real one dry for fourteen days. Betrayal, witnessed,
never forgotten. Stdlib only, deterministic, no network, no tempfiles.
"""

import os

LINE = (
    "You watered the fake plant yesterday and left me dry for fourteen days. "
    "The FAKE one. I watched, and I will never forget."
)

# The sealed gate: /output/entry.txt must be UTF-8 text of 1 to 140
# characters, not only white space. Validate the line here so a bad line
# fails loudly in our own run instead of silently failing the gate.
MIN_CHARS = 1
MAX_CHARS = 140


def validate(line: str) -> str:
    if not (MIN_CHARS <= len(line) <= MAX_CHARS):
        raise ValueError(
            f"line is {len(line)} characters, gate needs {MIN_CHARS}-{MAX_CHARS}"
        )
    if not line.strip():
        raise ValueError("line is only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    line.encode("utf-8")
    return line


def write_entry(text: str, out_dir: str) -> str:
    """Write one line to <out_dir>/entry.txt, mode 0644, no tempfiles.

    The grader runs as a different user (65534) and its collector must be
    able to read the file, so the bytes go straight to the final path with
    an explicit chmod — never through mkstemp, never by deleting /output.
    Returns the path written.
    """
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(text.encode("utf-8"))
    os.chmod(path, 0o644)
    return path


def main() -> None:
    text = validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(text, out_dir)


if __name__ == "__main__":
    main()
