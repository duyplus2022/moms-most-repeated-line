"""Your Mom's Most Repeated Line — make.fun entry.

Writes the one line to entry.txt in the output directory the grader
names (MAKEFUN_OUTPUT_DIR), falling back to /output.
"""

import os

LINE = (
    "Call me when you get home — a real call, not a text; if I don't "
    "hear from you by ten, I'm calling your sister, then your cousin, "
    "then the police, in that order."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 200 characters, one line only.
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    print(f"wrote {len(LINE)} characters to {path}")


if __name__ == "__main__":
    main()
