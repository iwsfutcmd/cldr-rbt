#!/usr/bin/env python3
"""Run the CLDR transform test data in this repo with PyICU or stock ICU4X.

Each common/transforms/<id>.xml is compiled from its <tRule> text, and
common/testData/transforms/<id>.txt is checked against it, in the format
CLDR's own TestTransforms reads: source TAB expected, '#' starts a comment.

    python3 tools/test_transforms.py [id ...]

A transform that is the inverse of another (ROUND_TRIPS) is also checked
the other way: the other transform must turn its output back into its
input, for every input in its test data (except groups whose title says
"one way") and every expected output in the other transform's test data (the
same).
Where the inverse is a chain of transforms, only the inputs are checked.

The four aksara → Latin transforms are built by tools/jv_reverse/build.py;
a run first checks that their XML is what that script builds.

The default engine is PyICU. Set RBT_ENGINE=icu4x to use the test adapter.
Exits non-zero on any failure.
"""

import os
import sys
import unicodedata
import xml.etree.ElementTree as ET
from pathlib import Path

ENGINE = os.environ.get("RBT_ENGINE", "pyicu")

ROOT = Path(__file__).resolve().parent.parent
TRANSFORMS = ROOT / "common" / "transforms"
TEST_DATA = ROOT / "common" / "testData" / "transforms"

# reverse transform → the transform, or chain of transforms, that undoes it
ROUND_TRIPS = {
    "jv-Latn-t-jv-java-m0-jgst": ("jv-Java-t-jv-latn-m0-jgst",),
    "jv-Latn-t-jv-java": ("jv-Java-t-jv-latn",),
    "jv-Latn-t-jv-java-m0-jgst-trad": ("jv-Java-t-jv-latn-m0-jgst",),
    "jv-Latn-t-jv-java-m0-trad": ("jv-Latn-t-jv-latn-m0-jgst", "jv-Java-t-jv-latn-m0-jgst"),
}


def load(xml_path: Path):
    # The DTD path in the DOCTYPE points into a CLDR checkout; ElementTree
    # does not fetch it.
    root = ET.parse(xml_path).getroot()
    rules = root.find("./transforms/transform/tRule").text
    if ENGINE == "icu4x":
        from rbt_icu4x import Transform

        return Transform(xml_path.stem, rules)
    if ENGINE != "pyicu":
        raise ValueError("RBT_ENGINE must be pyicu or icu4x")
    import icu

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


def cases_of(transform_id: str):
    """Yield (line number, source, expected, group title) from the test data."""
    data = TEST_DATA / f"{transform_id}.txt"
    group = ""
    for n, line in enumerate(data.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        if line.lstrip().startswith("#"):
            group = line.strip()
            continue
        if line.count("\t") != 1:
            raise ValueError(f"{data.name}:{n}: expected two tab-separated fields")
        source, expected = line.split("\t")
        yield n, source, expected, group


def round_trip(transform_id: str) -> int:
    chain = ROUND_TRIPS[transform_id]
    back_id = " ; ".join(chain)
    tr = load(TRANSFORMS / f"{transform_id}.xml")
    links = [load(TRANSFORMS / f"{i}.xml") for i in chain]
    inputs = [s for _, s, _, g in cases_of(transform_id) if "one way" not in g]
    if len(chain) == 1:
        inputs += [e for _, _, e, g in cases_of(chain[0]) if "one way" not in g]
    inputs = list(dict.fromkeys(inputs))
    failures = 0
    for source in inputs:
        there = tr.transliterate(source)
        again = there
        for link in links:
            again = link.transliterate(again)
        if again != source:
            failures += 1
            print(f"{transform_id} then {back_id}: {source}  {visible(source)}")
            print(f"  via {there}")
            print(f"  got {again}  {visible(again)}")
    print(f"{transform_id} then {back_id}: {len(inputs) - failures}/{len(inputs)} round-trip")
    return failures


def run(transform_id: str) -> int:
    tr = load(TRANSFORMS / f"{transform_id}.xml")
    failures = cases = 0
    data = TEST_DATA / f"{transform_id}.txt"
    for n, source, expected, _ in cases_of(transform_id):
        got = tr.transliterate(source)
        cases += 1
        if got != expected:
            failures += 1
            print(f"{data.name}:{n}: {source}")
            print(f"  expected {expected}  {visible(expected)}")
            print(f"  got      {got}  {visible(got)}")
    if not cases:
        raise ValueError(f"{data.name}: empty fixture set")
    print(f"{transform_id}: {cases - failures}/{cases} passed")
    if transform_id in ROUND_TRIPS:
        failures += round_trip(transform_id)
    extra = list(unicode_cases(transform_id))
    for source, expected in extra:
        got = tr.transliterate(source)
        if got != expected:
            failures += 1
            print(f"{transform_id}: {visible(source)}")
            print(f"  expected {visible(expected)}, got {visible(got)}")
    print(f"{transform_id}: {len(extra)} additional Unicode checks")
    return failures


def unicode_cases(transform_id: str):
    """Exercise combining sequences and boundaries outside the two-column format."""
    for _, source, expected, _ in cases_of(transform_id):
        # Out-of-filter text must retain its original code points.
        decomposed = "".join(unicodedata.normalize("NFD", c)
                             if unicodedata.name(c, "").startswith("LATIN ") else c
                             for c in source)
        if decomposed != source:
            yield decomposed, expected
    if transform_id not in ROUND_TRIPS:
        return

    # Use exact expected output, including the original whitespace sequence.
    first, second = ("haku", "hana") if "jgst" in transform_id else ("aku", "ana")
    for gap in (" ", "\t", "\n", "\r", "\r\n", "\u0085", "\u00a0", "\u2003",
                "\u2028", "\u2029", "\u202f", "\u3000"):
        for marked in ("\u200b" + gap, gap + "\u200b", "\u200b" + gap + "\u200b"):
            yield "ꦲꦏꦸ" + marked + "ꦲꦤ", first + gap + second
    yield "ꦲꦏꦸ\u200b\u200bꦲꦤ", first + " " + second
    yield "ꦲꦏꦸ\u200b, ꦲꦤ", first + ", " + second
    yield "e\u0301 ꦲꦏꦸ", "e\u0301 " + first
    yield "ꦲꦏꦸ👩\u200d💻ꦲꦤ", first + "👩\u200d💻" + second


def generated_up_to_date() -> bool:
    """The generated XML matches what tools/jv_reverse/build.py builds."""
    sys.path.insert(0, str(ROOT / "tools" / "jv_reverse"))
    import build

    stale = [
        name
        for name, text in build.build().items()
        if (TRANSFORMS / f"{name}.xml").read_text(encoding="utf-8") != text
    ]
    for name in stale:
        print(f"{name}: XML differs from tools/jv_reverse/build.py (rebuild it)")
    return not stale


def transform_ids() -> list[str]:
    xml = {p.stem for p in TRANSFORMS.glob("*.xml")}
    data = {p.stem for p in TEST_DATA.glob("*.txt")}
    if xml != data or not xml:
        raise ValueError(f"Unpaired or missing transforms and fixtures: {sorted(xml ^ data)}")
    return sorted(xml)


def main(argv: list[str]) -> int:
    ids = argv or transform_ids()
    ok = generated_up_to_date()
    return 1 if sum(run(i) for i in ids) or not ok else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
