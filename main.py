"""Write the excuse for The Funniest Excuse for Missing a Meeting."""

import os

EXCUSE = (
    "Sorry, boss — at 9:02 my calendar, alarm, and dignity snoozed "
    "together; only my guilt arrived on time."
)


def main() -> None:
    assert len(EXCUSE.split()) <= 20
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as entry_file:
        entry_file.write(EXCUSE + "\n")
    print(EXCUSE)


if __name__ == "__main__":
    main()
