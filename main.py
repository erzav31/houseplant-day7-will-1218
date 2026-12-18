import os

LINE = "Day 7 without water: I've updated my will, the cactus gets my sunlight, and you get the pot — I hope you enjoy explaining this to the other plants."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
