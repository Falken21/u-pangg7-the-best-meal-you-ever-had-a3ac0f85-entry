"""The Best Meal You Ever Had - a single-sentence entry.

The line names a specific dish (tinutuan), a specific place and
moment (dawn at my grandmother's table in Gorontalo), and concrete
sensory details (basil-scented steam fogging glasses, a burned
tongue) so the meal feels like one person's true memory rather
than general praise.
It is built as one clean sentence that reads aloud well and ends
on the small, staying image of keeping eating despite the burn.
"""

import os

TEXT = "The best meal I ever had was my grandmother's tinutuan at dawn in Gorontalo, basil-scented steam fogging my glasses as I burned my tongue on sweet corn and pumpkin and kept eating."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
