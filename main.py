"""Friday 5 PM Hotfix -- make.fun entry.

Writes one commit-message line to /output/entry.txt.
Python 3.13 standard library only; deterministic: same bytes every run.
"""

import os

LINE = "hotfix: Friday 5pm prod outage; fixed it, blamed the deploy, out by 5:01."


def main() -> None:
    # The grader runs the program with /output as its output directory.
    # OUTPUT_DIR exists only so a local test can point at a private directory
    # (this VM's /output is shared with other concurrent runs); it defaults
    # to /output and is never set by the entry itself.
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
