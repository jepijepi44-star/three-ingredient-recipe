"""Entry for the make.fun bounty "The 3-Ingredient Home Recipe That Tastes
Expensive" (u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f,
$2 USDC, top 3 paid).

The program writes one recipe line (at most 160 characters) to
/output/entry.txt, honouring MAKEFUN_OUTPUT_DIR when set. The line names
three cheap ingredients and the one trick that makes the dish taste like
fine dining: chicken thighs started skin-down in a cold pan and left
untouched, so the skin renders slowly and sets into amber glass instead
of steaming pale — the bistro method, no special equipment.
"""

import os

LINE = (
    "Chicken thighs, butter, lemon: skin-down in a cold pan, untouched "
    "12 minutes till the skin is amber glass, foaming lemon butter "
    "spooned over — bistro chicken."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} characters"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
