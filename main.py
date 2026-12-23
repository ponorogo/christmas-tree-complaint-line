import os

ENTRY = 'All 58 ornaments hang below my knees because the kids "helped"; in Christmas-morning photos, waist up, I\'m a naked pine in a party hat.'


def main():
    if not 1 <= len(ENTRY) <= 200 or "\n" in ENTRY:
        raise ValueError("ENTRY must be a single line of 1-200 characters")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
