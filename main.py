import os

ENTRY = "I've kept Gerald, your sourdough starter, alive longer than your three relationships combined, so at 2:06 he eats first. He shows up."


def main():
    assert len(ENTRY) <= 139
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
