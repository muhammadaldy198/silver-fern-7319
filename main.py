"""Write the one-sentence umbrella excuse to /output/entry.txt."""

import os

LINE = (
    "You remembered me at 8:47, after 19 months in the trunk, "
    "only for Chen's meeting, so at the station puddle I flipped "
    "and let the downpour introduce you first."
)


def main():
    line = LINE
    assert 1 <= len(line) <= 200
    assert "\n" not in line
    assert line == line.strip()
    assert "Chen" in line and "8:47" in line and "19 months" in line
    assert line.count(".") == 1 and line.endswith("introduce you first.")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
