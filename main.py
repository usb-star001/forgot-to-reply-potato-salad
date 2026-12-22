import os

LINE = (
    "I sent my yes to my mum instead of you at 9:14, then stayed silent "
    "for three days while she booked you a cabin and a potato salad."
)


def main():
    # Gate: one sentence, 200 characters or fewer, single line.
    assert "\n" not in LINE and 0 < len(LINE) <= 200, len(LINE)
    assert LINE.endswith(".") and LINE.count(".") == 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
