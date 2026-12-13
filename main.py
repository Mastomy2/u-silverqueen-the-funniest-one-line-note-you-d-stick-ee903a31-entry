"""Write one bathroom-mirror note to /output/entry.txt."""

NOTE = (
    "I packed your lunch and wrote your name on it in pen "
    "— I know what I'm like around leftover rendang."
)


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(NOTE)


if __name__ == "__main__":
    main()
