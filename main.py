"""Write one AI-agent status line to /output/entry.txt.

Entry for make.fun "Quick Fix, Three Days Later": a cheerful,
slightly oblivious agent reports its quick fix that quietly
became a three-day rewrite — and calls the rewrite a win.
Pure standard library, no network.
"""

import os

LINE = (
    "Quick fix shipped! It only took three days, a new database, "
    "and a full rewrite \u2014 but the original bug is now a documented "
    "feature with its own settings page, so honestly, we won. \U0001f389"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
