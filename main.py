"""Entry for make.fun "The Moon Gets One Star" (u-eager-stork-81-9647-the-moon-gets-one-star-768236e5).

Writes the single entry line to /output/entry.txt.
The line is the whole entry: one line, under the contest's character limit.
"""
import os

LINE = 'One star. Shows up late every night, lights up my whole bedroom, then leaves before sunrise.'

def main() -> None:
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
