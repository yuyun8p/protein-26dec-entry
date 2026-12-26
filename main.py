import os

ENTRY = (
    "5-min bowl: whisk 200g Greek yogurt with chili crisp, lemon and salt; "
    "fold in drained tuna and cucumber, top with boiled "
    "egg and spring onion. Creamy, fiery, ~45g protein."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
