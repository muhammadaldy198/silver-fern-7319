"""Write the one-sentence umbrella excuse to /output/entry.txt."""

import os

LINE = (
    "After 214 storms paying your bills and six patches, "
    "I flipped in the downpour at the bank before Nadia "
    "and claimed my own credit card."
)


def main():
    line = LINE
    assert 1 <= len(line) <= 200
    assert "\n" not in line
    assert line == line.strip()
    assert "Nadia" in line and "214 storms" in line and "six patches" in line
    assert line.count(".") == 1 and line.endswith("credit card.")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
