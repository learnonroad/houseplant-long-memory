import os

PARTS = [
    'Day 19 without water. I have kept your secrets, ',
    'your dust and one dead fly. The cactus is taking ',
    'notes, and unlike you, it will remember this.',
]
ENTRY = "".join(PARTS)


def write_entry():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    write_entry()
