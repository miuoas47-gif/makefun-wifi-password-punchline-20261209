"""Wi-Fi Password Punchline Sprint entry.

Prints exactly one joke line to $MAKEFUN_OUTPUT_DIR/entry.txt.
Standard library only, deterministic, no arguments.
"""

import os

LINE = (
    'My Wi-Fi password is "incorrect", so when guests type it wrong '
    'the router just agrees with them: "The password is incorrect."'
)


def validate(line):
    """Self-check: exactly one line, 1-200 chars, no trailing space."""
    assert isinstance(line, str)
    assert line == line.strip(), "line has leading/trailing whitespace"
    assert "\n" not in line and "\r" not in line, "line must be a single line"
    assert 1 <= len(line) <= 200, "line must be 1-200 characters"
    return line


def main():
    line = validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
