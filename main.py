"""Technically true excuse, traffic edition."""

import pathlib

EXCUSE_LINE = "I was not late leaving; I left at a time that mathematically guaranteed this exact traffic."


def emit_excuse():
    folder = pathlib.Path("/output")
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(EXCUSE_LINE, encoding="utf-8")
    print(EXCUSE_LINE)


if __name__ == "__main__":
    emit_excuse()
