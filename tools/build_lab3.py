"""Build the Lab 3 notebooks. Run from the repo root: .venv/bin/python -m tools.build_lab3"""

from pathlib import Path

from tools.lab3 import index, part_a, part_b, part_c, part_d, part_e, part_f
from tools.nb import write

OUT = Path(__file__).resolve().parents[1] / "labs" / "lab3"

NOTEBOOKS = {
    "00-index.ipynb": index.cells,
    "01-what-is-out-there.ipynb": part_a.cells,
    "02-what-comes-next.ipynb": part_b.cells,
    "03-who-decides-what-matters.ipynb": part_c.cells,
    "04-can-we-trust-it.ipynb": part_d.cells,
    "05-what-data-cannot-tell.ipynb": part_e.cells,
    "06-what-if-the-world-changes.ipynb": part_f.cells,
}

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for name, build in NOTEBOOKS.items():
        write(build(), OUT / name)
