"""One Funny Line entry for u-plucky-marten-98-one-funny-line-d685b47a.

Writes a single original one-liner to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set).

Pure stdlib, deterministic: no randomness, no clock, no network,
no files read. The text is one fixed literal.
"""

import os

LINE = "My goldfish hired a property manager, and now I pay rent to live in my own bathroom."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    text = LINE.strip()
    if not 1 <= len(text) <= 200 or not text.strip():
        raise ValueError("entry must be 1 to 200 characters, not only whitespace")
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
