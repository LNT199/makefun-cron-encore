import os

ENTRY = "Sorry, your cron ***** looked like five stars, so I encored the monthly report 43,199 times. Priya in Finance rated the last one one star."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
