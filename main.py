import os

LINE = "You ignored me at 20%, 10%, and 5% — so yes, this flicker is a slow clap. Enjoy the dark."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
