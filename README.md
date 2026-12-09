# cldr-rbt

New rule-based transforms (RBTs) for [CLDR](https://github.com/unicode-org/cldr), written and
tested here before they go upstream. The files sit at the paths they have in a CLDR checkout, so
they can be copied across as they are.

| Transform | From → to | Orthography | Notes |
|---|---|---|---|
| `jv-Java-t-jv-latn` | Javanese in Latin → aksara Jawa | Tata Tulis Aksara Jawa, Simplified (KAJ I, 2021) | [docs](docs/jv-Java-t-jv-latn.md) |

## Layout

- `common/transforms/<id>.xml`: the transform, in CLDR's XML format.
- `common/testData/transforms/<id>.txt`: its test cases, in the format CLDR's `TestTransforms`
  reads (source, tab, expected; `#` starts a comment; no blank lines).
- `docs/<id>.md`: sources, decisions and known limits for each transform.
- `tools/test_transforms.py`: runs the test data with PyICU.

## Testing

```sh
pip install PyICU
python3 tools/test_transforms.py            # every transform with test data
python3 tools/test_transforms.py jv-Java-t-jv-latn
```

In a CLDR checkout, after copying the files in, CLDR's own `TestTransforms` runs the same data.
