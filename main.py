import os

# Thesis: humans keep the edge because taste is refusing features, while
# an agent's default is to comply and add. One sentence, <=180 chars,
# written raw with no trailing newline.
ENTRY = (
    "Humans will still ship better everyday apps at the end of 2027, "
    "because taste means refusing features, and an agent's whole job "
    "is saying yes faster."
)

OUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
