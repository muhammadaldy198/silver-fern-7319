"""Write the one-sentence umbrella excuse to /output/entry.txt."""

import os

LINE = (
    "Your landlord Marta taped my eviction notice to the door "
    "at 8:03 after 214 drips, so in the hallway puddle I "
    "flipped and let the downpour move you out."
)


def main():
    line = LINE
    assert 1 <= len(line) <= 200
    assert "\n" not in line
    assert line == line.strip()
    assert "Marta" in line and "8:03" in line and "214 drips" in line
    assert line.count(".") == 1 and line.endswith("move you out.")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
