import os

LINE = "i carried your 4.2GB to 99% at 2:47am, then i blinked. on purpose. start over."

def main():
    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")

if __name__ == "__main__":
    main()
