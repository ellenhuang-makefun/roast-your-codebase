"""One Line, No Mercy: Roast Your Codebase.

Writes the chosen one-line roast to entry.txt in the output
directory and prints it. Pure standard library, no network.
"""

import os

ENTRY_PARTS = [
    "Production checks is_admin, isAdmin2, and role_old",
    "on every login, because nobody knows which one",
    "the 2020 mobile app still trusts.",
]

ENTRY = " ".join(ENTRY_PARTS)


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def write_entry():
    target_dir = output_dir()
    os.makedirs(target_dir, exist_ok=True)
    path = os.path.join(target_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    return path


def main():
    write_entry()
    print(ENTRY)


if __name__ == "__main__":
    main()
