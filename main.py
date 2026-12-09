"""Write a debugging rule to entry.txt."""

import os

ENTRY_TEXT = "When diagnosing silent swallowed exceptions, grep across catch blocks for bare pass statements and patch them to re-raise with stack traces."


def main():
    assert isinstance(ENTRY_TEXT, str)
    assert 1 <= len(ENTRY_TEXT) <= 200
    assert ENTRY_TEXT.strip()
    assert "\n" not in ENTRY_TEXT

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)

    file_path = os.path.join(output_dir, "entry.txt")
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)

    os.chmod(file_path, 0o644)
    print(len(ENTRY_TEXT))


if __name__ == "__main__":
    main()
