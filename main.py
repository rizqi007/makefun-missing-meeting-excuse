"""Print a one-sentence excuse for forgetting an important meeting."""

ENTRY = (
    "I rehearsed my update in the shower so well that "
    "I honestly thought I'd already delivered it."
)


def main():
    print(ENTRY)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
