"""The Dinner Table Argument Line.

Writes one unpopular food opinion (local judge winner) to /output/entry.txt.
"""
import os

OPINION = (
    "Ketchup on eggs is not a crime, it's the only honest thing "
    "happening at this table, and your plain omelette knows it."
)


def write_entry() -> None:
    if not OPINION.strip():
        raise ValueError("opinion must not be blank")
    if len(OPINION) > 180:
        raise ValueError("opinion exceeds 180 characters")
    target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target_dir, exist_ok=True)
    with open(os.path.join(target_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(OPINION)


if __name__ == "__main__":
    write_entry()
