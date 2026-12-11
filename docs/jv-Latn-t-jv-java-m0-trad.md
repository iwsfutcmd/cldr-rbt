# jv-Latn-t-jv-java-m0-trad: Javanese, Traditional aksara Jawa → Latin (PUJL)

Reads aksara written in the **Traditional** spelling of *Tata Tulis Aksara Jawa* and puts them into
everyday Latin Javanese (PUJL). It is [jv-Latn-t-jv-java](jv-Latn-t-jv-java.md) with word spaces:
Traditional spelling changes letters inside a word and never writes some signs there, so where the
unchanged forms stand, a word has ended.

*ꦒꦸꦱ꧀ꦠꦶꦄꦭ꧀ꦭꦃꦥꦫꦶꦁꦫꦲ꧀ꦩꦠ꧀* → *gusti Allah paring rahmat* (jv-Latn-t-jv-java: *gusti
Allahparingrahmat*), *ꦏꦕꦁꦲꦶꦗꦺꦴ* → *kacang ijo*, *ꦥꦱꦂꦏꦺꦴꦠ* → *pasar kota*.

The Traditional chain, `jv-Latn-t-jv-latn-m0-jgst; jv-Java-t-jv-latn-m0-jgst`, turns the output
back into the same aksara, except for murda and mahaprana, which PUJL writes as the plain letter.
For Simplified aksara, use jv-Latn-t-jv-java: Simplified writes wignyan, cecak and layar inside
words (*ꦧꦁꦏꦶꦠ꧀* bangkit), and this transform would split them there. For a lossless Latin of
Traditional aksara, use [jv-Latn-t-jv-java-m0-jgst-trad](jv-Latn-t-jv-java-m0-jgst-trad.md), which
puts its spaces in the same places.

## Source

Tim Kongres Aksara Jawa I Yogyakarta. *Tata Tulis Aksara Jawa: Simplified dan Tradisional*.
Yogyakarta: Dinas Kebudayaan (Kundha Kabudayan) DIY, 2021 (KAJ), its Traditional system. Pages
cited are printed pages; PDF page = printed page + 15. The rules read here are the ones
[jv-Latn-t-jv-latn-m0-jgst](jv-Latn-t-jv-latn-m0-jgst.md) writes.

## Where a word ends

A space goes in at each of these, and a word that starts with ha after it loses the ha, as at any
other word start:

| Aksara | Output | Why |
|---|---|---|
| ꦏꦕꦁꦲꦶꦗꦺꦴ, ꦒꦗꦃꦩꦠꦶ | kacang ijo, gajah mati | wignyan and cecak only close a word (pp. 84-85); inside one, h and ng take a pasangan (ꦩꦲ꧀ꦏꦺꦴꦠ *mahkota*, ꦧꦔ꧀ꦏꦶꦠ꧀ *bangkit*) |
| ꦥꦱꦂꦏꦺꦴꦠ, ꦥꦱꦂꦆꦗꦺꦴ | pasar kota, pasar Ijo | inside a word the consonant after layar is doubled (ꦏꦂꦩ꧀ꦩ *karma*), or is ṣa, ṇa, or ya with pengkal (ꦏꦂꦰ *karsa*, ꦮꦂꦟ *warna*, ꦱꦏꦂꦪꦾ *sakarya*) (pp. 84, 97-98); a swara or a plain consonant with a vowel after layar starts a word |
| ꦥꦱꦂꦏ꧀ꦭꦼꦮꦼꦂ, ꦥꦱꦂꦱ꧀ꦭꦩꦼꦠ꧀ | pasar klewer, pasar slamet | the first consonant of a cluster after layar is doubled too, and sa is ṣa even before a pasangan |
| ꦒꦢ꧀‌ꦩ꧀ꦒꦶ | gad mgi | a visible pangkon (with ZWNJ) instead of a third tier: inside a word KAJ puts pasangan side by side (p. 126) |
| ꦥꦶꦫꦁꧏꦲꦶꦏꦶ | pirang2 iki | pangrangkep repeats the word before it (p. 34) |
| ꦥꦏ꧀ꦱꦭꦶꦩ꧀ | pak salim | ka with pasangan sa is kṣa in a word (p. 126) |
| ꦠꦸꦭꦶꦱ꧀ꦕꦫ, ꦭꦤ꧀ꦝꦸꦮꦶꦠ꧀ | tulis cara, lan dhuwit | na and sa before ca ja ṭa ḍa are ña ṇa śa ṣa in a word (pp. 125, 128-129) |

Layar before ha, nga, nya or ra is not doubled in a word either (*ꦢꦶꦂꦲꦩ꧀* dirham,
*ꦔꦧ꧀ꦢꦸꦂꦫꦲ꧀ꦩꦤ꧀* Ngabdurrahman), nor before a consonant that closes the word (*ꦱ꧀ꦩꦂꦠ꧀*
smart), so those are left as they are. So is sa before pasangan ka followed by u: the suffix *-ku*
keeps sa (*ꦧꦼꦫꦱ꧀ꦏꦸ* berasku, p. 117). Rekan (ts, z, kh) are not assimilated.

A space goes in only where KAJ's spelling rules show a word end. So none goes in:
- before a rekan after layar, which KAJ gives no example of (*ꦥꦂꦥ꦳ꦸꦩ꧀* stays *parfum*);
- before na or sa that closes a word after layar (*ꦥꦼꦂꦱ꧀* *pers*);
- at nga before la, wa, cakra or pengkal, which jv-Latn-t-jv-java reads as a word start (*iki
  nglumpuk*): Traditional writes ng so inside a word too (*ꦥꦔ꧀ꦭꦶꦩ* panglima, *ꦲꦢꦶꦤꦶꦔꦿꦠ꧀*
  Hadiningrat), so *ꦲꦶꦏꦶꦔ꧀ꦭꦸꦩ꧀ꦥꦸꦏ꧀* comes out *ikinglumpuk*.

Nor at pasangan ha, though no Javanese word has a consonant before ha, because Arabic loans do
(*ꦱꦸꦧ꧀ꦲꦤ꧀* subhan): as in jv-Latn-t-jv-java, *ꦩꦔꦤ꧀ꦲꦠꦶ* comes out *manganhati*, and only after k,
t, d and g does a space keep PUJL from reading kh, th, dh or gh (*arek arek*). Telling the two
apart needs a dictionary.

Measured against the source's own spaces, on 156 sentences written for a review of these
transforms, this transform restores 100 of 210 word boundaries and puts none in a word (sentences
whose letters come out different, *manganhati* for *mangan ati*, cannot be compared). On 20,000
random Javanese-shaped phrases put through the Traditional chain, it puts 32 in a word, all at
clusters no Javanese word has (*tyl*, *kyw*).

## Otherwise as jv-Latn-t-jv-java

Everything in [jv-Latn-t-jv-java](jv-Latn-t-jv-java.md) holds, with these differences:

- **Two vowels in a word.** Traditional writes ha or a glide between them (pp. 127-128: *lungaa*
  ꦭꦸꦔꦲ, *biologi* ꦧꦶꦪꦺꦴꦭꦺꦴꦒꦶ), so a swara after a vowel starts a word or takes ˆ, where
  jv-Latn-t-jv-java reads Simplified's *maaf* and *néutron*.
- **Pa cerek and nga lelet with tarung** are *reu* and *leu*: *ꦉꦴꦔꦼꦴ* → *reungeu* (p. 67).
  jv-Latn-t-jv-java reads ꦉꦴ as *re*, because Simplified writes *re* with it: in Traditional the
  tarung is the vowel eu.
- **Nga before la, wa, cakra, pengkal** stays in the word (above).
- **A visible pangkon for a third tier** is a space (above); jv-Latn-t-jv-java reads it as
  nothing, since Simplified also writes one inside a word (*gamblang*).
- **Taling** before a word end that Traditional spelling shows (above), or a third tier, is è:
  *ꦏꦧꦺꦃꦲꦏꦸ* → *kabèh aku* (jv-Latn-t-jv-java's [taling](jv-Latn-t-jv-java.md#taling) holds
  too). Traditional does not double a consonant before a suffix (p. 124), so *ꦝꦺꦮꦺꦏꦺ* is *dhéwéké*.

## Where KAJ disagrees with itself

Two of KAJ's own spellings break the rules above, and would be read with a word break:

- *Airlangga* is ꦍꦂꦭꦁꦒ on p. 67, with layar before an undoubled la and cecak inside the word;
  it comes out *ˆAir lang ga*. Followed: the rules on pp. 84-85, which give ꦍꦂꦭ꧀ꦭꦔ꧀ꦒ.
  Check: whether p. 67 means a different spelling for names.
- *kandha* is ꦏꦤ꧀ꦝ on p. 98, with na; it comes out *kan dha*. The same word is ꦏꦟ꧀ꦝ on pp. 92
  and 104. Followed: rule k (p. 128). Check: p. 98 against pp. 92 and 104.

See [jv-Latn-t-jv-latn-m0-jgst](jv-Latn-t-jv-latn-m0-jgst.md#where-kaj-disagrees-with-itself).

## Limits

- Most word boundaries are still not shown: a vowel-final word before any consonant, and a
  consonant-final word before a pasangan of a letter that does not assimilate (*ꦭꦤ꧀ꦱꦥꦶ*
  lansapi).
- A root ending in *-sku* (rare) is read as sa + the suffix.
- Text in Simplified spelling, or mixed, gets word breaks inside words.

## Testing

The rules are generated from those of jv-Latn-t-jv-java: edit `tools/jv_reverse/` and run
`python tools/jv_reverse/build.py`. The test data is kept by hand.

`tools/test_transforms.py` checks that the XML is what `build.py` makes, then the test data, then that the Traditional chain turns each output
back into its aksara, for every case but the last group (marked "one way": KAJ's *Chandra* and
*Jhanaka*, with ca murda and ja mahaprana). The aksara are the Traditional aksara of
jv-Latn-t-jv-latn-m0-jgst's test data and KAJ's Traditional examples in jv-Java-t-jv-latn-m0-jgst's,
with two groups of their own: word ends, and the same signs inside a word.
