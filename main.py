import os

LINE = 'Sorry, I set three reminders, then confidently reminded everyone else and somehow never reminded myself to actually attend.'


def main() -> None:
    print(LINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or ("/output" if os.path.isdir("/output") else "")
    if output_dir:
        try:
            os.makedirs(output_dir, exist_ok=True)
            with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
                f.write(LINE + "\n")
        except OSError:
            pass


if __name__ == "__main__":
    main()
