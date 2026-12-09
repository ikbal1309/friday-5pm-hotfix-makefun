from pathlib import Path

COMMIT_MESSAGE = "Restore prod checkout broken by Friday 4:58pm migration"


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(f"{COMMIT_MESSAGE}\n", encoding="utf-8")


if __name__ == "__main__":
    main()
