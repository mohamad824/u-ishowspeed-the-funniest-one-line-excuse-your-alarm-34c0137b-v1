from pathlib import Path

ENTRY = "I told you your thumb hit snooze at 6:00; I pressed it myself to see if you'd believe it, you did, and I'm still sleeping on the apology."


def main():
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
