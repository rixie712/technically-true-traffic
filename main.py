import os

# Mathematically Guaranteed Traffic, first draft after team review.
ENTRY = 'I was not late leaving; I left at a time that mathematically guaranteed this exact traffic.'


def main():
    """Write the entry where the judge expects it."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
