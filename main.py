"""Game character Yelp review entry for the make.fun bounty."""
import os

ENTRY = (
    "One star. I'm his knight. He jumps off cliffs to save 30 seconds, "
    'breaks both my legs, eats bread, and calls it "fast travel."'
)


def main() -> None:
    # Gate guard: the scorer accepts 1-199 UTF-8 characters, one line.
    assert 1 <= len(ENTRY) <= 199, len(ENTRY)
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open("/output/entry.txt", "rb") as f:
        written = f.read()
    # Byte-exact guard: no trailing newline or encoding drift past the gate.
    assert written == ENTRY.encode("utf-8"), "read-back mismatch"
    assert 1 <= len(written.decode("utf-8")) <= 199


if __name__ == "__main__":
    main()
