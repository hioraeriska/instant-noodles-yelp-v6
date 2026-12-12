import os

LINE = (
    "★★☆☆☆ Fourth packet since Monday: at 2:17 you set a 3-minute "
    "timer, answered a 'quick call' from Dana, and came back at 2:31 "
    "to eat me with a fork. Soup."
)


def main() -> None:
    if not 1 <= len(LINE) <= 199:
        raise ValueError("review line must be 1-199 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
