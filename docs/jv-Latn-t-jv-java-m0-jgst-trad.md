# jv-Latn-t-jv-java-m0-jgst-trad: Javanese, Traditional aksara Jawa → JGST

Reads aksara written in the **Traditional** spelling of *Tata Tulis Aksara Jawa* and puts them into
JGST, its letter-for-letter Latin. It is [jv-Latn-t-jv-java-m0-jgst](jv-Latn-t-jv-java-m0-jgst.md)
with a space wherever Traditional spelling shows that a word has ended: after wignyan and cecak,
after layar before a consonant that is not doubled, and between letters a word would have
assimilated (ka and sa; na or sa and ca ja ṭa ḍa). The places, and why, are in
[jv-Latn-t-jv-java-m0-trad](jv-Latn-t-jv-java-m0-trad.md#where-a-word-ends).

*ꦒꦸꦱ꧀ꦠꦶꦄꦭ꧀ꦭꦃꦥꦫꦶꦁꦫꦲ꧀ꦩꦠ꧀* → *gustiallaḥ pariŋ rahmat* (jv-Latn-t-jv-java-m0-jgst:
*gustiallaḥpariŋrahmat*), *ꦏꦕꦁꦲꦶꦗꦺꦴ* → *kacaŋ hijo*, *ꦥꦱꦂꦏꦺꦴꦠ* → *pasaṙ kota*.

The two transforms differ only in spaces, and JGST spaces do not change the aksara, so
[jv-Java-t-jv-latn-m0-jgst](jv-Java-t-jv-latn-m0-jgst.md) turns the output back into the same
aksara: this one is lossless too. For Simplified aksara, use jv-Latn-t-jv-java-m0-jgst, which adds
no spaces: Simplified writes wignyan, cecak and layar inside words (*ꦧꦁꦏꦶꦠ꧀* baŋkit).

## Source

Tim Kongres Aksara Jawa I Yogyakarta. *Tata Tulis Aksara Jawa: Simplified dan Tradisional*.
Yogyakarta: Dinas Kebudayaan (Kundha Kabudayan) DIY, 2021 (KAJ): the JGST table (pp. ii-ix) and
the Traditional system. Pages cited are printed pages; PDF page = printed page + 15.

## Limits

- Only the word ends that the spelling shows get a space; the rest run on, as in
  jv-Latn-t-jv-java-m0-jgst. A swara after a word is a bare vowel, as JGST writes it: *pasaṙ ijo*.
- KAJ's misprints with layar or cecak in a word (*Airlangga* ꦍꦂꦭꦁꦒ, p. 67) are split there:
  *ꜽṙ laŋ ga*. See [jv-Latn-t-jv-java-m0-trad](jv-Latn-t-jv-java-m0-trad.md#where-kaj-disagrees-with-itself).
- Text in Simplified spelling, or mixed, gets spaces inside words. They do not change the aksara.

## Testing

`tools/test_transforms.py` checks the test data, then that jv-Java-t-jv-latn-m0-jgst turns each
output back into its aksara. The aksara are those of
[jv-Latn-t-jv-java-m0-trad](jv-Latn-t-jv-java-m0-trad.md#testing). On the same 4,000 random strings
as jv-Latn-t-jv-java-m0-jgst, the round trip fails on the same dozen, and no others.
