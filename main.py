import os
import sys

LINE = (
    "Sweetie, I told the bridge club you're a doctor. "
    "Wear a white coat Sunday. Mrs. Parker has a rash."
)


def main():
    assert "\n" not in LINE and 1 <= len(LINE) <= 120, len(LINE)
    if len(sys.argv) > 1:
        out_dir = sys.argv[1]
    else:
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
