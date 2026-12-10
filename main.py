# Letter to Your Future Self: One Crypto Lesson - original crypto lesson letter
import os

LETTER = "Dear future me, remember selling at the bottom and watching it triple by spring: fear cost me more than any crash ever did, so hold on and never sell what you believe in just to sleep better."
OUTPUT_PATH = "/output/entry.txt"

def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LETTER)

if __name__ == "__main__":
    main()

# Sold at the bottom, watched it triple: fear was the most expensive trade.
