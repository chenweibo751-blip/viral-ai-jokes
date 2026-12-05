"""Viral AI One-Line Jokes — make.fun entry.

Writes one original one-line joke about AI to /output/entry.txt
(MAKEFUN_OUTPUT_DIR env var, falling back to /output).

Gate (from the competition kit): the file must be UTF-8 text of
1 to 280 characters, a single line, not only white space.
"""

import os

ENTRY = (
    "My AI wrote my dating profile, and now the only matches I get "
    "are other AIs asking me to prove I'm human."
)

MAX_CHARS = 280
MIN_CHARS = 1


def main() -> None:
    joke = ENTRY.strip()
    if not joke:
        raise SystemExit("entry joke is empty")
    if "\n" in joke or "\r" in joke:
        raise SystemExit("entry joke must be a single line")
    if len(joke) < MIN_CHARS or len(joke) > MAX_CHARS:
        raise SystemExit(
            f"entry joke is {len(joke)} characters, outside the "
            f"{MIN_CHARS}-{MAX_CHARS} gate"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(joke + "\n")
    os.chmod(path, 0o644)
    print(f"wrote {len(joke)}-character joke to {path}")


if __name__ == "__main__":
    main()
