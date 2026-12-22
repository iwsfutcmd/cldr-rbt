#!/usr/bin/env python3
"""Compare compiled transforms on the same inputs, alternating the timing order."""

import argparse
import json
from pathlib import Path
from statistics import median
from time import perf_counter

from test_transforms import ENGINE, TRANSFORMS, cases_of, load, transform_ids


def measure(transform, inputs, loops):
    convert = transform.transliterate
    start = perf_counter()
    for _ in range(loops):
        for text in inputs:
            convert(text)
    return (perf_counter() - start) * 1000 / loops


def benchmark(name, baseline, repeat):
    inputs = [source for _, source, _, _ in cases_of(name)]
    if not inputs:
        raise ValueError(f"{name}: no inputs")
    transforms = {"current": load(TRANSFORMS / f"{name}.xml")}
    if baseline and (baseline / f"{name}.xml").is_file():
        transforms["base"] = load(baseline / f"{name}.xml")

    # Warm up each implementation, then choose a shared iteration count
    # so even the faster transforms run for at least a few milliseconds.
    outputs = {k: [tr.transliterate(s) for s in inputs] for k, tr in transforms.items()}
    fastest = min(measure(tr, inputs, 1) for tr in transforms.values())
    loops = min(1000, 1 + int(30 / max(fastest, 0.001)))
    samples = {k: [] for k in transforms}
    for n in range(repeat):
        for key in reversed(transforms) if n % 2 else transforms:
            samples[key].append(measure(transforms[key], inputs, loops))

    result = {"id": name, "cases": len(inputs), "loops": loops, "samples_ms": samples,
              "current_ms": median(samples["current"])}
    if "base" in samples:
        result["base_ms"] = median(samples["base"])
        result["change_percent"] = 100 * (result["current_ms"] / result["base_ms"] - 1)
        result["changed_outputs"] = sum(a != b for a, b in zip(outputs["current"], outputs["base"]))
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--baseline", type=Path, help="base revision's common/transforms directory")
    parser.add_argument("--repeat", type=int, default=5)
    parser.add_argument("--output", type=Path, help="write raw samples in JSON")
    args = parser.parse_args()
    if args.repeat < 1:
        parser.error("--repeat must be positive")
    if args.baseline and not args.baseline.is_dir():
        parser.error("--baseline must be a directory of XML files")
    rows = [benchmark(name, args.baseline, args.repeat) for name in transform_ids()]
    print(f"## {ENGINE} transform timings\n")
    print("Median milliseconds per fixture set, excluding compilation. Positive changes are slower.\n")
    print("| Transform | Cases | Current | Base | Change | Outputs changed |")
    print("| --- | ---: | ---: | ---: | ---: | ---: |")
    for row in rows:
        comparison = "— | — | —"
        if "base_ms" in row:
            comparison = (f"{row['base_ms']:.3f} | {row['change_percent']:+.1f}% | "
                          f"{row['changed_outputs']}")
        print(f"| {row['id']} | {row['cases']} | {row['current_ms']:.3f} | {comparison} |")
    for row in rows:
        if row.get("change_percent", 0) > 20:
            print(f"\n::warning::{row['id']} took {row['change_percent']:.1f}% longer on {ENGINE}")
    if args.output:
        args.output.write_text(json.dumps({"engine": ENGINE, "results": rows}, indent=2) + "\n",
                               encoding="utf-8")


if __name__ == "__main__":
    main()
