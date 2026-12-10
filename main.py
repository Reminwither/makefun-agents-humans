import os

ENTRY = (
    "By the end of 2027 agents will ship better everyday apps because "
    "shipping became a search, not a craft: ten thousand designs tried "
    "overnight beats one human bet per quarter."
)

OUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
