import os

EXCUSE = (
    "I arrived at nine with Dana's slides, presented them to six "
    "strangers, and only then checked the invite."
)


def main():
    # One sentence, eighteen words: the wrong room did the damage.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as entry_file:
        entry_file.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
