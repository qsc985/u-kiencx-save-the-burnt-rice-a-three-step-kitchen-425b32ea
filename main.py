"""Save the Burnt Rice: write the three-step rescue to entry.txt."""

import os

TEXT = (
    "1. Off heat now: pot on a wet towel, lid ajar, 2 min. "
    "Cooling halts scorch; steam vents smoke.\n"
    "2. Spoon only pale top rice into a bowl, stopping well above "
    "the dark layer; never scrape or stir.\n"
    "3. Fluff gently, dry-towel cover 5 min to air, serve loose. "
    "Dinner saved."
)


def main() -> None:
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        out_dir = "/output"
    else:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
