import os

LINE = (
    "I didn't lose your holey grey gym sock; after 900 spins swallowing "
    "your coins, tissues and bra hooks, I kept it as back pay."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
