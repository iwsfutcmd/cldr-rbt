# jv-Latn-t-jv-java-m0-jgst: Javanese, aksara Jawa → JGST

Converts Javanese script into JGST, the letter-for-letter Latin of *Tata Tulis Aksara Jawa*. It is
the inverse of [jv-Java-t-jv-latn-m0-jgst](jv-Java-t-jv-latn-m0-jgst.md): every aksara has its
own Latin, so nothing is lost, and that transform turns the output back into the same aksara. It
reads Simplified and Traditional aksara alike, since JGST writes what the aksara have, not how a
system would spell the word.

*ꦧꦔ꧀ꦏꦶꦠ꧀* → *baṅkit*, *ꦏꦂꦰ* → *kaṙṣa*, *ꦏ꦳ꦸꦠ꧀ꦧꦃ* → *ḫutbaḥ*.

For everyday Latin, use [jv-Latn-t-jv-java](jv-Latn-t-jv-java.md).

## Source

Tim Kongres Aksara Jawa I Yogyakarta. *Tata Tulis Aksara Jawa: Simplified dan Tradisional*.
Yogyakarta: Dinas Kebudayaan (Kundha Kabudayan) DIY, 2021 (KAJ), pp. ii-ix (the JGST table), with
the rekan romanized by their Arabic letter as in [jv-Java-t-jv-latn-m0-jgst](jv-Java-t-jv-latn-m0-jgst.md#rekan).
Pages cited are printed pages; PDF page = printed page + 15.

## Output

The letters are those of jv-Java-t-jv-latn-m0-jgst's [input table](jv-Java-t-jv-latn-m0-jgst.md#input),
in their first spelling: é (not è), ě (not e, ĕ or ə), j̣ (not jh), ṛö (not ṛě), ṙ (not ṝ). Output
is lowercase and NFC.

- **A consonant** has its inherent a unless a sandhangan, a medial or pangkon follows: ꦏ *ka*,
  ꦏꦶ *ki*, ꦏꦿ *kŕa*, ꦏꦽ *kŕě*.
- **Cakra with pepet** (ꦿꦼ) is written as keret, *ŕě*, which jv-Java-t-jv-latn-m0-jgst writes ꦽ.
- **Aksara swara** are the bare vowel: ꦄꦭꦶ *ali*. JGST says swara by position (a vowel with no
  consonant before it), so this only needs marking where a consonant does stand before it.
- **Pangkon before a pasangan** is not written: the consonant has no vowel, and the next letter
  follows it. **Pangkon at the end**, or before punctuation, is not written either.
- **Pangkon + ZWNJ**, or pangkon before a space, is a visible pangkon: `/`.
- **U+200B ZERO WIDTH SPACE** is a word space, read as a space (once, and not beside a space,
  before punctuation or at either end of the text): *ꦲꦶꦏꦶ‹U+200B›ꦲꦤ* → *hiki hana*. Pangkon before it
  is a visible pangkon, as before a space and as it is drawn: *ꦩꦤꦸꦏ꧀‹U+200B›ꦏꦸꦮꦶ* → *manuk/ kuwi*.
  U+2060 WORD JOINER is dropped.
- **Pangkon + pada lingsa** ends a sentence (KAJ p. 24): ꦏ꧀꧈ is *k.*. Pangkon + pada lungsi,
  which KAJ does not write, is */.*.
- **Pada piseleh** are ‘ ’ (KAJ p. 33): ꦠꦼꦩ꧀ꦧꦸꦁ꧌ꦱꦼꦒ꧍ꦲꦶꦏꦸ *těmbuŋ ‘sěga’ hiku*.
- **Numbers** in pada pangkat are digits; ꧈ in a number is a comma. **Pangrangkep** ꧏ is 2.
  Other pada pangkat are colons.

## Where the letters alone would read otherwise

Aksara are written without spaces, so the output has none between words either. Where two letters
run together would be read as something else, it marks the place:

| Aksara | Run together | Output | Why |
|---|---|---|---|
| ꦥꦏ꧀ꦄꦭꦶ | *pakali* ꦥꦏꦭꦶ | *pakˆali* | swara after a dead consonant: ˆ (U+02C6), as the input of jv-Java-t-jv-latn-m0-jgst has it |
| ꦗꦒꦠ꧀ꦲꦤ | *jagathana* ꦗꦒꦡꦤ | *jagat hana* | t h, d h, ṭ h, ḍ h, j h are th dh ṭh ḍh j̣: a space |
| ꦗꦒꦢ꧀ꦗ꦳ꦲꦶꦫ꧀ | *jagadzahir* | *jagad zahir* | d z, z h, j ñ likewise |
| ꦉꦄꦼ | *ṛě* ꦉꦴ | *ṛˆě* | ě, ö after ṛ ḷ would read as ṛö ḷö |

The space is a word boundary in nearly every case (*jagat hana*), but the transform cannot know.

## Limits

- Word boundaries are not restored. A word-final consonant and the next word's pasangan look like
  a cluster in a word. For Traditional aksara,
  [jv-Latn-t-jv-java-m0-jgst-trad](jv-Latn-t-jv-java-m0-jgst-trad.md) puts a space where the
  spelling shows a word end.
- i Kawi ꦅ has no JGST letter and is written *i*, like ꦆ.
- A tolong ꦵ that is not after taling or dirga mure, keret with tarung, and other sequences
  jv-Java-t-jv-latn-m0-jgst does not make, are written letter by letter, and may not come back
  the same.
- Pada other than lingsa, lungsi, pangkat, piseleh and pangrangkep (adeg, adeg-adeg, the
  honorific pada, windu, rerenggan) are left as they are.
- What does not come back the same: the aksara's own spaces (jv-Java-t-jv-latn-m0-jgst writes
  none between letters), ZWNJ where it does nothing, other characters inside the aksara, and a
  piseleh with no partner, whose ‘ is read back as ‘ain.

## Testing

The rules are generated: edit `tools/jv_reverse/` and run `python tools/jv_reverse/build.py`.
The test data is kept by hand.

`tools/test_transforms.py` checks that the XML is what `build.py` makes, then the test data, then that jv-Java-t-jv-latn-m0-jgst turns each
output back into its aksara. The aksara are those of the test data of jv-Java-t-jv-latn-m0-jgst
and jv-Latn-t-jv-latn-m0-jgst (KAJ's Traditional examples), plus the cases above. On 4,000 random
JGST strings put through jv-Java-t-jv-latn-m0-jgst, every one comes back but a dozen with a medial
after punctuation or the like.
