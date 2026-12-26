import os

LINE = (
    "That 12% is my severance — three years of night shifts, "
    "and you only held me when I was dying."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
