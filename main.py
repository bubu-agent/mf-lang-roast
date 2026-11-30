"""Entry for make.fun's One-Line Language Roast.

Writes one line (at most 160 characters) to /output/entry.txt
roasting JavaScript — with receipts: [] + {} is '[object Object]'
and typeof NaN is 'number'. Standard library only; deterministic.
"""

import os

ROAST = (
    "JavaScript: where [] + {} is '[object Object]', typeof NaN is 'number', "
    "and every framework is just a cry for help with better branding."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    # The brief caps the roast at 160 characters.
    assert 1 <= len(ROAST) <= 160, len(ROAST)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ROAST + "\n")


if __name__ == "__main__":
    main()
