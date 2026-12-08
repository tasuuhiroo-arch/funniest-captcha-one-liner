"""Entry for make.fun's Funniest CAPTCHA One-Liner bounty.

Writes one line, in the CAPTCHA's own voice, to entry.txt.
"""

import os

ENTRY_TEXT = "Select all the traffic lights. Wrong. Again. I don't know what one looks like either - but only one of us gets locked out for it, and it isn't me."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)
    print(out_path)


if __name__ == "__main__":
    main()
