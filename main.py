"""Entry for make.fun — The Worst Sentence in a Code Review.

The program writes a single sentence to /output/entry.txt. The sentence
is the worst thing a developer could hear from a reviewer: the reviewer
understood nothing in the diff except a typo, and even the typo is
spelled wrong. It is funny because it is specific (a diff, a typo),
sounds like something a real reviewer would say in one breath, and is
not one of the stock complaints the judge is told to discount.

The gate: /output/entry.txt must be UTF-8 text, 1 to 280 characters,
and not only whitespace. This module enforces those limits before
writing, so a mistake fails here instead of at the sealed scorer.
"""

import os

SENTENCE = (
    "The only thing I understood in this diff was the typo, "
    "and you spelled that wrong too."
)

MAX_LENGTH = 280


def build_entry() -> str:
    sentence = SENTENCE.strip()
    if not sentence:
        raise ValueError("entry sentence is empty")
    if len(sentence) > MAX_LENGTH:
        raise ValueError(
            f"entry is {len(sentence)} characters, over the {MAX_LENGTH} limit"
        )
    if "\n" in sentence or "\r" in sentence:
        raise ValueError("entry must be a single line")
    return sentence


def output_path() -> str:
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(directory, exist_ok=True)
    return os.path.join(directory, "entry.txt")


def main() -> None:
    path = output_path()
    entry = build_entry()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(entry + "\n")
    # Read it back: the file the grader gates must be exactly the
    # sentence validated above, byte for byte apart from the newline.
    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != entry + "\n":
        raise ValueError("entry.txt does not match the validated sentence")
    print(path)


if __name__ == "__main__":
    main()
