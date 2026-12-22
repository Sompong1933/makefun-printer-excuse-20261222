#!/usr/bin/env python3
"""Write the printer's one-line jam excuse to /output/entry.txt.

The excuse avoids the stock page-47 / boarding-pass / tired-machine
jokes. This printer folds one specific page of a visa renewal into
an accordion, at a specific minute, and blames a colour cartridge
that has been lying about being empty for months: a petty grudge
only this machine could hold. Standard library only, no network.
"""

import os

MOMENT = "I folded page 2 of your visa renewal into an accordion at 8:57"
CARTRIDGE = "my cyan cartridge has claimed empty since March"
PUNCHLINE = "and it wanted a witness who couldn't walk away"


def build_line() -> str:
    """Assemble the entry line and enforce the contest gate.

    Gate: /output/entry.txt is UTF-8 text of 1 to 160 characters,
    exactly one English line in the printer's first-person voice,
    no title and no quotation marks around the whole line. The
    word checks guard the visa-page premise so a later tweak
    cannot quietly turn the excuse generic.
    """
    line = f"{MOMENT}; {CARTRIDGE} {PUNCHLINE}."
    assert "\n" not in line and "\r" not in line
    assert 1 <= len(line) <= 160, len(line)
    assert line.startswith("I ")
    assert not line.startswith(('"', "'"))
    assert "visa renewal" in line and "cyan cartridge" in line
    assert "accordion" in line and "8:57" in line
    assert "tired" not in line and "page 47" not in line
    assert "http" not in line and "www." not in line
    return line


def main() -> None:
    line = build_line()
    out_path = os.environ.get("ENTRY_TXT", "/output/entry.txt")
    folder = os.path.dirname(os.path.abspath(out_path))
    os.makedirs(folder, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(line)
    print(line)


if __name__ == "__main__":
    main()
