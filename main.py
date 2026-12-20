import os

ENTRY = (
    "You watered me in March, hid me in the bathroom for your party "
    "in June, and tell guests I'm 'low maintenance' — I'm not low "
    "maintenance, I'm dying quietly."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
