# cldr-rbt

New rule-based transforms (RBTs) for [CLDR](https://github.com/unicode-org/cldr), written and
tested here before they go upstream. The files sit at the paths they have in a CLDR checkout, so
they can be copied across as they are.

| Transform | From → to | Orthography | Notes |
|---|---|---|---|
| `jv-Java-t-jv-latn` | Javanese in Latin → aksara Jawa | Tata Tulis Aksara Jawa, Simplified (KAJ I, 2021) | [docs](docs/jv-Java-t-jv-latn.md) |
| `jv-Latn-t-jv-latn-m0-jgst` | Javanese in Latin (PUJL) → JGST | Tata Tulis Aksara Jawa, Traditional (KAJ I, 2021) | [docs](docs/jv-Latn-t-jv-latn-m0-jgst.md) |
| `jv-Java-t-jv-latn-m0-jgst` | JGST → aksara Jawa | JGST, letter for letter (KAJ I, 2021) | [docs](docs/jv-Java-t-jv-latn-m0-jgst.md) |
| `jv-Latn-t-jv-java-m0-jgst` | aksara Jawa → JGST | JGST, letter for letter (KAJ I, 2021) | [docs](docs/jv-Latn-t-jv-java-m0-jgst.md); the inverse of the last |
| `jv-Latn-t-jv-java` | aksara Jawa → Javanese in Latin (PUJL) | Simplified and Traditional (KAJ I, 2021) | [docs](docs/jv-Latn-t-jv-java.md); lossy |
| `jv-Latn-t-jv-java-m0-jgst-trad` | Traditional aksara Jawa → JGST, with word spaces | Traditional (KAJ I, 2021) | [docs](docs/jv-Latn-t-jv-java-m0-jgst-trad.md) |
| `jv-Latn-t-jv-java-m0-trad` | Traditional aksara Jawa → Javanese in Latin (PUJL), with word spaces | Traditional (KAJ I, 2021) | [docs](docs/jv-Latn-t-jv-java-m0-trad.md); lossy |

For Traditional aksara from everyday Latin, chain the second and third:
`jv-Latn-t-jv-latn-m0-jgst; jv-Java-t-jv-latn-m0-jgst`.

## Layout

- `common/transforms/<id>.xml`: the transform, in CLDR's XML format.
- `common/testData/transforms/<id>.txt`: its test cases, in the format CLDR's `TestTransforms`
  reads (source, tab, expected; `#` starts a comment; no blank lines).
- `docs/<id>.md`: sources, decisions and known limits for each transform.
- `tools/jv_reverse/build.py`: generates the four reverse transforms (aksara → Latin) from the
  parts beside it; `--check` says whether the XML is up to date. Edit the parts, not the XML.
  Their test data is kept by hand.
- `tools/test_transforms.py`: checks that the generated XML is up to date, runs the test data with
  PyICU, and checks that each reverse transform round-trips through the one it inverts.

## Testing

```sh
pip install PyICU
python3 tools/test_transforms.py            # every transform with test data
python3 tools/test_transforms.py jv-Java-t-jv-latn
```

In a CLDR checkout, after copying the files in, CLDR's own `TestTransforms` runs the same data.

## Upstreaming

`m0-jgst` names the Javanese General System of Transliteration, and `m0-trad` the readings of
Traditional aksara. Neither is in CLDR yet. Their entries for `common/bcp47/transform.xml` are on
the branch `ccr-25018a53-ikgl6e` of iwsfutcmd/cldr (not yet submitted to CLDR):

```xml
<type name="jgst" description="Javanese General System of Transliteration (Kongres Aksara Jawa I, 2021)" since="50"/>
<type name="trad" description="transform variant for a traditional orthography" since="50"/>
```

(`since` is the CLDR release that takes them.) `m0-jgst-trad` follows CLDR's
`und-Latn-t-und-ethi-m0-alaloc-geminate`, where a second m0 subtag names a variant of the first;
CLDR does not register those second subtags. The names are open to review before they go upstream.
