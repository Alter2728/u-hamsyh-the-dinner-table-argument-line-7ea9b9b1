"""The Dinner Table Argument Line — writes the entry line to /output/entry.txt."""
import os

# Final line (local judge winner, 71/100).
LINE = "Ketchup on eggs is not a crime, it's the only honest thing happening at this table, and your plain omelette knows it."


def main() -> None:
    assert 1 <= len(LINE) <= 180, f"line must be 1-180 chars, got {len(LINE)}"
    assert LINE.strip(), "line must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
