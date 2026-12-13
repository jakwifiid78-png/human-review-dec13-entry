"""One-line product review of being human, star rating included."""

import os

# Single sentence, under 25 words and 180 characters, rating as the punchline.
REVIEW = (
    "Tried returning it, but my birth certificate isn't a receipt "
    "and support calls every defect 'aging' — ★★☆☆☆"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
