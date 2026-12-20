"""Funniest text your dog would send you.

Draft thinking: a dog text should be lowercase, breathless and
emotionally inconsistent, swinging between guilt, hunger and love
in one message. Short fragments with periods mimic a dog mashing
send after every thought. A P.S. and P.P.S. pile-on is a good tag.
"""

import os

# Final: ps/pps pile-on, pillow claim, then love as the last word.
LINE = (
    "hi. you left 4 minutes ago. i ate a shoe, forgave you, and "
    "now i'm starving. bring chicken. ps. your pillow is mine. "
    "pps. hurry again. i love you."
)

MAX_CHARS = 160


def main() -> None:
    # Normalize whitespace; keep the lowercase dog voice untouched.
    line = " ".join(LINE.split())
    assert 0 < len(line) <= MAX_CHARS, (
        f"line is {len(line)} chars, limit {MAX_CHARS}"
    )
    assert "\n" not in line, "entry must stay on a single line"
    assert line == line.strip(), "entry must not have edge whitespace"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(line)
    os.chmod(out_path, 0o644)
    print(f"{len(line)}/{MAX_CHARS} chars: {line}")


if __name__ == "__main__":
    main()
