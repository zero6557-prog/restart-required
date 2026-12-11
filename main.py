import os

LINE = "Restart required to install updates. Your 40 unsaved tabs have been noted, weighed, and found less important than a security patch for a printer you don't own."


def main():
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 199 characters,
    # not only white space. Fail loudly instead of writing an invalid entry.
    assert 1 <= len(LINE) <= 199, f"entry is {len(LINE)} chars, must be 1-199"
    assert LINE.strip(), "entry must not be only white space"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
