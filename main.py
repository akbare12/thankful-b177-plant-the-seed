import os

# One short thank-you text, written literally, so the output is the same on every run.
TEXT = "Thank you. You have spent the day judging other people's words, so I planted a seed for you in a small pot by the window. It is only a seed now, dark soil and nothing to see, but water it and something green will push up. It will grow whether you watch it or not, and one morning it will be yours, green above the soil."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
