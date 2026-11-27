import os

PART_A = "Monday doesn't knock. Monday is already inside, sitting in your chair, "
PART_B = "drinking your coffee, asking where the report is."

REVIEW = "".join((PART_A, PART_B))


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(REVIEW)


if __name__ == "__main__":
    main()
