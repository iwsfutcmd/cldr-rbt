# jv-Latn-t-jv-java: Javanese, aksara Jawa → Latin (PUJL)

Converts Javanese script into everyday Latin Javanese (PUJL), as *Tata Tulis Aksara Jawa* pairs
the two: e is pepet, é taling, o taling tarung. It reads Simplified and Traditional aksara. For
Simplified aksara it is the inverse of [jv-Java-t-jv-latn](jv-Java-t-jv-latn.md): that transform
turns the output back into the same aksara. PUJL does not write everything aksara do, so this
transform is lossy: for a lossless Latin, use [jv-Latn-t-jv-java-m0-jgst](jv-Latn-t-jv-java-m0-jgst.md).

*ꦔꦗꦏ꧀ꦄꦧ꧀ꦢꦸꦭ꧀* → *ngajak Abdul*, *ꦧꦥꦏ꧀‌ꦲꦶꦧꦸ* → *bapak, ibu*, *ꦏꦂꦩ꧀ꦩ* (Traditional) → *karma*.

## Source

Tim Kongres Aksara Jawa I Yogyakarta. *Tata Tulis Aksara Jawa: Simplified dan Tradisional*.
Yogyakarta: Dinas Kebudayaan (Kundha Kabudayan) DIY, 2021 (KAJ). Pages cited are printed pages;
PDF page = printed page + 15.

## What is lost

| Aksara | PUJL | |
|---|---|---|
| murda ꦟ ꦑ ꦡ ꦯ ꦦ ꦓ ꦨ ꦖ ꦘ, mahaprana ꦜ ꦞ ꦙ ꦰ, ꦬ | as the plain letter: n k t s p g b c ny, th dh j s, r | ꦣ is *dh*, KAJ's own code point for dha |
| dirga ꦴ ꦷ ꦹ, ꦻ, ꦻꦴ, ꦼꦴ | a i u, ai, au, eu | |
| taling ꦺ | é, or è where its syllable closes a root or a word | see [Taling](#taling) |
| rekan | kh gh dz ts sy zh z ‘ ḥ sh f v x q (p. 8); ꦭ꦳ dl, ꦡ꦳ th | ꦝ꦳ and ꦣ꦳ are both *zh* |
| pa cerek ꦉ ꦉꦴ, nga lelet ꦊ ꦋ | re, le | |

## Taling

The aksara do not say é or è, but Javanese syllables do: Robson & Wibisono write è in 99% of
syllables that close a root or a word (*kabèh*, *senèn*, *dhèwèk*) and é in 99% of open final
ones (*kéri*). Since the aksara run words together, taling is è only where they show such an end,
and é elsewhere:

- a doubled consonant, which Simplified writes for a root's last consonant before a suffix that
  starts with a vowel (pp. 44-47), and older books before a word that does: *ꦝꦺꦮꦺꦏ꧀ꦏꦺ* →
  *dhéwèkké*, *ꦲꦶꦗꦺꦤ꧀ꦤꦺ* → *ijènné*;
- wignyan, cecak, layar or pangkon before punctuation, a space, a comma pangkon or the end:
  *ꦏꦧꦺꦃ* → *kabèh*, *ꦲꦺꦭꦺꦏ꧀‌ꦲꦶꦧꦸ* → *élèk, ibu*;
- a dead consonant before a word start (pa cerek, nga lelet, swara).

Inside a run of words the first syllables keep é (*ꦒꦺꦝꦺꦒ꧀* → *gédhèg*, for *gèdhèg*), and so does
taling before a visible pangkon for a third tier, which Simplified also writes inside a word
(*énclok*, *gèmblok*). Choosing é or è there takes the words apart, which is a dictionary's work.

## Where words start

Aksara are written without spaces, and the output keeps the aksara's own spaces (after
punctuation) but adds none of its own, except where the aksara show that a word starts:

- **U+200B ZERO WIDTH SPACE** is a word space: writers and tools that know where words end mark
  them so in aksara that run on. It is read as a space, once, and not beside a space, before
  punctuation or at either end of the text, so the rules below see a word start after it
  (*ꦲꦶꦏꦶ‹U+200B›ꦲꦤ* → *iki ana*, *ꦔꦗꦏ꧀‹U+200B›ꦄꦧ꧀ꦢꦸꦭ꧀* → *ngajak Abdul*). U+2060 WORD JOINER
  says that no word ends there, and is dropped; before a swara it makes the swara a vowel inside
  the word, as KAJ writes a loan's (*ꦧ‹U+2060›ꦆꦠ꧀* → *bait*, *ꦥ‹U+2060›ꦈꦭꦸꦱ꧀* → *paulus*),
  where without it a swara starts a word (*ꦧꦆꦠ꧀* → *ba It*).
- **Ha starting a word is not written** (*ꦲꦏꦸ* → *aku*): at the start of the text, after a space
  or punctuation. Inside a run it stays *h*, since the aksara do not say whether a word starts
  there (*ꦮꦺꦴꦁꦲꦥꦶꦏ꧀* → *wonghapik*).
- **Ha after wignyan, cecak or layar** may start a word or not, so it is left alone: Simplified
  writes a root's last consonant twice before a suffix (KAJ pp. 44-50: *ꦲꦺꦴꦩꦃꦲꦺ* → *omahhé*,
  *omahé*), and Arabic loans have ha after a consonant (*panghasilan*, *dirham*); but *ꦫꦮꦸꦃꦲꦤ* →
  *rawuhhana* (*rawuh ana*). A dictionary can tell them apart.
- **Pasangan ha** is not read as a word start, though no Javanese word has a consonant before
  ha, because Arabic loans do (*subhan*, *ilham*, *madhhab*): *ꦩꦔꦤ꧀ꦲꦠꦶ* → *manganhati*.
  Telling the two apart needs a dictionary. After k, t, d and g a space goes in all the same,
  since PUJL would read kh, th, dh or gh: *ꦲꦉꦏ꧀ꦲꦉꦏ꧀* → *arek arek*, *ꦗꦸꦩ꧀ꦔ꦳ꦠ꧀ꦲꦶꦏꦸ* →
  *jum‘at iku*. ‘ain before ha takes none: *ꦩꦔ꦳꧀ꦲꦢ꧀* → *ma‘had*.
- **Swara after a word** is a capitalized word (pp. 6-7): *ꦔꦗꦏ꧀ꦄꦧ꧀ꦢꦸꦭ꧀* → *ngajak Abdul*,
  *ꦒꦸꦱ꧀ꦠꦶꦄꦭ꧀ꦭꦃ* → *gusti Allah*. Inside a word, aa and éu take swara (pp. 58-62), and come out as
  they are (*maaf*, *néutron*, and after a capitalized swara *ꦧꦸꦄꦄꦤ꧀* → *bu Aan*). Where neither says it, at the start of a sentence or in a word,
  swara takes ˆ (U+02C6), which jv-Java-t-jv-latn reads: *ꦄꦭ꧀ꦭꦃ* → *ˆAllah*.
- **Pa cerek and nga lelet after a dead consonant** start a word (p. 7): *ꦧꦥꦏ꧀ꦉꦩꦸꦏ꧀* → *bapak
  remuk*, *ꦥꦼꦊꦩ꧀ꦊꦒꦶ* → *pelem legi*.
- **Nga before la, wa, cakra, pengkal** (p. 41) starts a word: *ꦲꦶꦏꦶꦔ꧀ꦭꦸꦩ꧀ꦥꦸꦏ꧀* → *iki
  nglumpuk*. In Traditional aksara ng inside a word is also ꦔ꧀ (*pangling* ꦥꦔ꧀ꦭꦶꦁ), which comes
  out *pa ngling*.
- **A dead consonant and a pasangan that PUJL would read as one letter or a cluster** are split:
  *ꦭꦤ꧀ꦒꦼꦭꦱ꧀* → *lan gelas* (not *ng*), *ꦱꦼꦫꦠ꧀ꦫꦩ* → *serat rama* (not cakra), *ꦮꦶꦠ꧀ꦱꦮꦺꦴ* →
  *wit sawo* (not *ts*); likewise d z, and r or y after any dead consonant.

## Punctuation and numbers

- **Pangkon + ZWNJ** is a comma (p. 24): *ꦧꦥꦏ꧀‌ꦲꦶꦧꦸ* → *bapak, ibu*. Where it stands for a third
  tier (p. 126), it is nothing: *ꦧꦼꦤꦶꦏ꧀‌ꦏ꧀ꦭꦩ꧀ꦧꦶ* → *benikklambi*.
- **Pangkon + pada lingsa** is a full stop (p. 24). Other lingsa and lungsi are , and .
- **Pada pangkat** around digits is dropped; between letters it opens a quotation, with the comma
  jv-Java-t-jv-latn takes into it (p. 31): *ꦔꦼꦤ꧀ꦢꦶꦏ꧇ꦱꦥ* → *ngendika, “sapa*; before lingsa, lungsi
  or the end it closes one; elsewhere it is a colon. Pangkon before a number is the comma it took:
  *ꦱꦼꦤꦺꦤ꧀꧇꧘꧇* → *senèn, 8*.
- **Pada piseleh** are single quotation marks (p. 33), with a word's ha dropped after the opening
  one: *ꦠꦼꦩ꧀ꦧꦸꦁ꧌ꦱꦼꦒ꧍ꦲꦶꦏꦸ* → *tembung ‘sega’ iku*. **Pada adeg** ꧊ is a quotation mark too (p.
  29): “ where it opens one, ” where it closes the one open.
- **A letter and pada lingsa** run on is an abbreviation (pp. 30, 63), the last letter with lingsa
  or lungsi, a vowel written with swara: *ꦫ꧈ꦩ꧈ ꦱꦸꦭꦂꦠ* → *R.M. sularta*, *ꦫ꧈ꦄ꧈ ꦏꦂꦠꦶꦤꦶ* → *R.A.
  kartini*, *ꦥ꧈ꦏ꧈ꦱ꧉* → *P.K.S.* Only where a word starts: in *ꦥꦏ꧀ꦄ꧈* the letter is not read as one.
- Numbers lose their thousands separators (*10000*); a decimal or time separator is a comma.
  Pangrangkep ꧏ is 2, and ends a word: *ꦥꦶꦫꦁꧏꦲꦶꦏꦶ* → *pirang2 iki*.
- Pada with no Latin counterpart pass through: adeg-adeg ꧋, pada luhur, madya and andap, windu,
  rerenggan.

## Traditional aksara

Traditional spelling is read back to PUJL where it differs: nc and nj written with nya (p. 38),
*ꦏꦚ꧀ꦕ* → *kanca*; the consonant doubled after layar (rangkep sigeg, p. 127), *ꦏꦂꦩ꧀ꦩ* → *karma*,
a rekan too, *ꦥꦂꦥ꦳꧀ꦥ꦳ꦸꦩ꧀* → *parfum*;
ya with pengkal after layar, *ꦱꦏꦂꦪꦾ* → *sakarya*; ng and h closing a syllable in a word, which
need nothing (*ꦧꦔ꧀ꦏꦶꦠ꧀* → *bangkit*, *ꦩꦲ꧀ꦏꦺꦴꦠ* → *mahkota*). The output of Traditional aksara is
not checked against jv-Java-t-jv-latn, which writes Simplified.

For text known to be Traditional, [jv-Latn-t-jv-java-m0-trad](jv-Latn-t-jv-java-m0-trad.md) also
puts in the word spaces that Traditional spelling shows (*ꦥꦱꦂꦏꦺꦴꦠ* → *pasar kota*).

## Limits

- Words that start with h lose it (*hawa* → *awa*). A nasal prefix keeps the ha it is written with
  (*ꦲꦤ꧀ꦢꦢꦶ* → *andadi*, p. 40): *andadi* and *ndadi* are the same aksara.
- Ha between vowels, which jv-Java-t-jv-latn writes after a (*saiki* ꦱꦲꦶꦏꦶ), stays: *sahiki*,
  *mahu*, *bahé*. Glides stay too: *sosiyal*, *kuwalitas*.
- Capitals are only those of swara; sentences and names otherwise start lowercase.

## Testing

The rules are generated: edit `tools/jv_reverse/` (the rule parts and `build.py`) and run
`python tools/jv_reverse/build.py`, not the XML. The test data is kept by hand.

`tools/test_transforms.py` checks that the XML is what `build.py` makes, then the test data, then that jv-Java-t-jv-latn turns each output
back into its aksara, for every case but the Traditional group (marked "one way"). The aksara are
those of jv-Java-t-jv-latn's test data and KAJ's Traditional examples (from jv-Latn-t-jv-latn-m0-jgst's
test data), plus the cases above. On about 6,000 strings of jv-Java-t-jv-latn's output, random ones
included, the round trip fails only on strings no Javanese text has: consonants standing alone as
words, five-consonant clusters, punctuation run into letters.
