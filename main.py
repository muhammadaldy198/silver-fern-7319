"""Write the one-sentence umbrella excuse to /output/entry.txt."""

import os

LINE = (
    "Crossing guard Rosa logged me dripping on 214 schoolchildren at "
    "8:03, so at the zebra-crossing puddle I flipped and let the "
    "downpour take attendance."
)


def main():
    line = LINE
    assert 1 <= len(line) <= 200
    assert "\n" not in line
    assert line == line.strip()
    assert "Rosa" in line and "8:03" in line and "214 schoolchildren" in line
    assert line.count(".") == 1 and line.endswith("take attendance.")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
