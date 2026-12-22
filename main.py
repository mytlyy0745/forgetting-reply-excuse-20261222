import os

LINE = "I saw your text while juggling a live goldfish, a leaking soy-sauce packet, and my dignity; three days on, the goldfish and stain survived — my dignity didn't."


def main():
    assert LINE == LINE.strip()
    assert "\n" not in LINE and "\r" not in LINE
    assert 1 <= len(LINE) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
