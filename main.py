from pathlib import Path

FORMULA_PART = (
    "FORMULA: '[PRODUCT, colour/material], centred, [ANGLE: 45° three-quarter], "
    "[LENS: 85mm], [LIGHTING: large softbox left, white fill right, rim light behind], "
    "[BACKGROUND: seamless pure-white sweep], [STYLE: clean e-commerce hero shot], "
    "sharp focus, true colour, soft shadow under base, no hands/props/text, "
    "square crop, product fills 85% frame.' Swap only bracketed slots."
)

EXAMPLE_PART = (
    "EXAMPLE: 'Matte black ceramic mug, centred, 45° three-quarter, 85mm, "
    "large softbox left, white fill right, rim light behind, "
    "seamless pure-white sweep, clean e-commerce hero shot, sharp focus, "
    "true colour, soft shadow under base, no hands/props/text, square crop, "
    "mug fills 85% frame.'"
)

ENTRY = " ".join((FORMULA_PART, EXAMPLE_PART))


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
