import os

ENTRY = (
    "Sorry — I opened the call link at 8:59; the update I'd postponed for a month "
    "picked that minute to stop asking."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
