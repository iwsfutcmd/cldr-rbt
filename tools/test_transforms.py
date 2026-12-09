#!/usr/bin/env python3
"""Run the CLDR transform test data in this repo with PyICU.

Each common/transforms/<id>.xml is compiled from its <tRule> text, and
common/testData/transforms/<id>.txt is checked against it, in the format
CLDR's own TestTransforms reads: source TAB expected, '#' starts a comment.

    python3 tools/test_transforms.py [id ...]

Needs PyICU (pip install PyICU). Exits non-zero on any failure.
"""

import sys
import unicodedata
import xml.etree.ElementTree as ET
from pathlib import Path

import icu

ROOT = Path(__file__).resolve().parent.parent
TRANSFORMS = ROOT / "common" / "transforms"
TEST_DATA = ROOT / "common" / "testData" / "transforms"


def load(xml_path: Path) -> icu.Transliterator:
    # The DTD path in the DOCTYPE points into a CLDR checkout; ElementTree
    # does not fetch it.
    root = ET.parse(xml_path).getroot()
    rules = root.find("./transforms/transform/tRule").text
    return icu.Transliterator.createFromRules(
        xml_path.stem, rules, icu.UTransDirection.FORWARD
    )


def visible(s: str) -> str:
    """Show invisible and combining characters as \\u escapes."""
    return "".join(
        f"\\u{ord(c):04X}"
        if unicodedata.category(c) in ("Cf", "Cc", "Mn", "Mc", "Zs")
        else c
        for c in s
    )


def run(transform_id: str) -> int:
    tr = load(TRANSFORMS / f"{transform_id}.xml")
    failures = cases = 0
    data = TEST_DATA / f"{transform_id}.txt"
    for n, line in enumerate(data.read_text(encoding="utf-8").splitlines(), 1):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        source, expected = line.split("\t")[:2]
        got = tr.transliterate(source)
        cases += 1
        if got != expected:
            failures += 1
            print(f"{data.name}:{n}: {source}")
            print(f"  expected {expected}  {visible(expected)}")
            print(f"  got      {got}  {visible(got)}")
    print(f"{transform_id}: {cases - failures}/{cases} passed")
    return failures


def main(argv: list[str]) -> int:
    ids = argv or sorted(
        p.stem for p in TEST_DATA.glob("*.txt") if (TRANSFORMS / f"{p.stem}.xml").exists()
    )
    return 1 if sum(run(i) for i in ids) else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
