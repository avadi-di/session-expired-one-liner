"""Session-expired one-liner entry: one line, written to /output/entry.txt."""
import os

ENTRY = "Your session has expired. We watched you type for forty minutes, said nothing, and then deleted you anyway. Please log in again."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()