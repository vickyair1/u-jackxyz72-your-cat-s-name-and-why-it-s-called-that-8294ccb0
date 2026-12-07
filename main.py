"""Entry for make.fun bounty: Your Cat's Name and Why It's Called That: One Line.

Writes the single-line entry (the cat's name and why it is called that)
to /output/entry.txt, as the competition harness expects.
The name doubles as the story: a vet's cage note she now answers to.
"""

import os

ENTRY = (
    "Her name is Do Not Feed \u2014 the vet wrote it on her cage after "
    "surgery, and she still comes running when she hears it."
)


def main() -> None:
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
