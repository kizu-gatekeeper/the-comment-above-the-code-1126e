"""Write this entry's one-line comment above fragile code to entry.txt."""

import os

ENTRY = "// DO NOT TOUCH. This works by accident, and the accident has seniority over all of us now."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/tmp/out")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
