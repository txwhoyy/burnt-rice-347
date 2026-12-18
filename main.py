#!/usr/bin/env python3
"""Save the burnt rice: a three-step kitchen rescue."""
import os
import stat

ENTRY = (
    "1. Large spoon: lift clean top rice to a warm bowl, stop before crust; "
    "don't scrape or stir. "
    "2. Lay white bread on rice, cover with damp towel, rest 10 minutes "
    "to absorb burnt smell. "
    "3. Discard bread, fork-fluff without pressing, remove dark bits, "
    "serve fluffy, separate."
)


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    print(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
