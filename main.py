import os

SENTENCE = (
    "Make each daily check-in evolve your badge at 7, 30, and 100 days, "
    "and let minting that badge be the only way to rescue a missed day, "
    "so users check in daily to grow a badge worth showing and mint to "
    "save the streak behind it."
)


def main() -> None:
    text = SENTENCE.strip()
    if not 1 <= len(text) <= 240:
        raise ValueError(f"entry must be 1-240 characters, got {len(text)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
