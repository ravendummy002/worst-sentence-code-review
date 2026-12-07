import os

LINE = "I read all 400 lines of this diff and the only thing I learned is that you named a variable after your ex."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
