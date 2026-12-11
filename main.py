import os

ENTRY = "Day 19 without water. I have kept your secrets, your dust and one dead fly. The cactus is taking notes, and unlike you, it will remember this."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
