# jv-Java-t-jv-latn-m0-jgst: Javanese, JGST → aksara Jawa

Converts Javanese in the Javanese General System of Transliteration (JGST) into Javanese script.
JGST is the letter-for-letter Latin that the first Kongres Aksara Jawa set beside the everyday
Latin, PUJL. Every aksara has its own Latin in it, so this transform makes no spelling choices:
it writes the aksara that the JGST names. Spelling choices are made before it, by
[jv-Latn-t-jv-latn-m0-jgst](jv-Latn-t-jv-latn-m0-jgst.md) (PUJL → JGST in KAJ's Traditional
system), and the two chained turn everyday Latin into Traditional aksara:

```
jv-Latn-t-jv-latn-m0-jgst ; jv-Java-t-jv-latn-m0-jgst
```

## Source

Tim Kongres Aksara Jawa I Yogyakarta. *Tata Tulis Aksara Jawa: Simplified dan Tradisional*.
Yogyakarta: Dinas Kebudayaan (Kundha Kabudayan) DIY, 2021 (KAJ). The JGST table is on its
pp. ii-ix. The Kongres decision (Komisi I) is on p. 157 of the PDF. Expected forms in the test data
were checked on page images, not the PDF's text layer.

## Input

| JGST | Aksara | |
|---|---|---|
| k ḳ q g g̣ ṅ c c̣ j j̣ (or jh) jñ ñ | ꦏ ꦑ ꦐ ꦒ ꦓ ꦔ ꦕ ꦖ ꦗ ꦙ ꦘ ꦚ | |
| ṭ ṭh ḍ ḍh ṇ t th d dh n | ꦛ ꦜ ꦝ ꦞ ꦟ ꦠ ꦡ ꦢ ꦣ ꦤ | |
| p p̣ b ḅ m y r ṟ l w ś ṣ s h | ꦥ ꦦ ꦧ ꦨ ꦩ ꦪ ꦫ ꦬ ꦭ ꦮ ꦯ ꦰ ꦱ ꦲ | |
| ŕ, ŕě, ỿ | cakra ꦿ, keret ꦽ, pengkal ꦾ | after a consonant |
| a ā i ī u ū é ꜽ o õ ꜹ ã ě ö | (inherent) ꦴ ꦶ ꦷ ꦸ ꦹ ꦺ ꦻ ꦺꦴ ꦺꦵ ꦻꦴ ꦻꦵ ꦼ ꦼꦴ | after a consonant |
| a ā i ī u ū é ꜽ o ꜷ ě ö | ꦄ ꦄꦴ ꦆ ꦇ ꦈ ꦈꦴ ꦌ ꦍ ꦎ ꦎꦴ ꦄꦼ ꦄꦼꦴ | anywhere else: swara |
| ṛ ṛö ḷ ḷö | ꦉ ꦉꦴ ꦊ ꦋ | |
| ṙ (ṝ) ŋ ḥ ṃ | layar ꦂ, cecak ꦁ, wignyan ꦃ, candrabindu ꦀ | |
| / | pangkon ꧀ | |
| , . : " | ꧈ ꧉ ꧇ ꧇ | |
| 2 after a letter | pangrangkep ꧏ | *piraŋ2* ꦥꦶꦫꦁꧏ |
| digits | ꧐-꧙ between pada pangkat | *10.000* ꧇꧑꧐꧐꧐꧐꧇ |

Also accepted: è for é; e, ĕ, ə for ě; precomposed or decomposed letters; capitals (aksara has
no case); jh and jạ for j̣; ṛě for ṛö. See [Where KAJ disagrees with itself](#where-kaj-disagrees-with-itself).

## What it does

- **A vowel right after a consonant** is that consonant's sandhangan. **Any other vowel** is
  aksara swara. JGST writes ha where there is one (*hibu* ꦲꦶꦧꦸ), so *ibu* is ꦆꦧꦸ.
- **A consonant with no vowel** takes the next consonant or swara as its pasangan, inside a word
  or across a space (aksara are written without spaces): *kěṙtas ěmas/* ꦏꦼꦂꦠꦱ꧀ꦄꦼꦩꦱ꧀. Before
  anything else, punctuation, a digit or the end, it takes pangkon.
- **`/` is pangkon.** Before a letter it also gets ZWNJ (U+200C), so that fonts show the pangkon
  and do not make a pasangan of the letter: *bapak/ hibu* ꦧꦥꦏ꧀‌ꦲꦶꦧꦸ.
- **Three tiers** are written as the JGST has them. KAJ allows them only in some cases (p. 126).
  Where it does not, the JGST should have `/`, as jv-Latn-t-jv-latn-m0-jgst writes it.
- **Punctuation** is as in [jv-Java-t-jv-latn](jv-Java-t-jv-latn.md). A comma after a dead
  consonant is dropped, because the pangkon does its work.

## Rekan: an extension

KAJ's JGST table gives the cecak telu (U+A9B3) no Latin of its own (p. vi). Its rekan table in
the Simplified section (p. 8) gives each rekan a JGST, in three kinds:

| Rekan | ꦏ꦳ | ꦒ꦳ | ꦰ꦳ | ꦯ꦳ | ꦲ꦳ | ꦡ꦳ | ꦢ꦳ | ꦗ꦳ | ꦔ꦳ | ꦥ꦳ | ꦮ꦳ | ꦱ꦳ | ꦭ꦳ | ꦣ꦳ | ꦑ꦳ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| KAJ's JGST (p. 8) | ḳa | g̣a | ṣa | śa | ha | tha | dza | za | ‘a | fa | va | tsa | dla | zha | xa |
| Here | k⃛a | g⃛a | ṣ⃛a | ś⃛a | h⃛a | th⃛a | d⃛a, dza | j⃛a, za | ṅ⃛a, ‘a | p⃛a, fa | w⃛a, va | s⃛a | l⃛a | dh⃛a, zha | ḳ⃛a, xa |

- **ḳ g̣ ṣ ś**, the JGST of ꦑ ꦓ ꦰ ꦯ, which KAJ also uses for those letters as murda (p. 5:
  *ḳaŋjěŋ śunan ḳuduś/* ꦑꦁꦗꦼꦁꦯꦸꦤꦤ꧀ꦑꦸꦢꦸꦯ꧀). So in KAJ, *ḳa* is both ꦑ and ꦏ꦳.
- **ha and tha**, the JGST of ꦲ and ꦡ, so ꦲ꦳ and ꦡ꦳ cannot be told from them.
- **PUJL digraphs** for the rest. dz, zh, z, f, v, x and ‘ are not otherwise JGST and are read as
  rekan here. ts and dl are not: they are clusters in Javanese (*ndlosor*), so KAJ's *tsa* and
  *dla* come out as ꦠ꧀ꦱ and ꦢ꧀ꦭ.

So that every rekan has a spelling of its own, the cecak telu here has a Latin: U+20DB COMBINING
THREE DOTS ABOVE, written after the letter that bears it. It is not in KAJ. The cecak telu itself,
꦳, is read the same way. ḳ g̣ ṣ ś ha tha keep the meaning of the JGST table (ꦑ ꦓ ꦰ ꦯ ꦲ ꦡ), and
jv-Latn-t-jv-latn-m0-jgst writes rekan with U+20DB. The rekan are those of KAJ's tables (pp. 8, 68).

| JGST | k⃛ | g⃛ | d⃛ | j⃛ | p⃛ | w⃛ | s⃛ | ṣ⃛ | ś⃛ | h⃛ | ḍ⃛ | th⃛ | dh⃛ | ḳ⃛ | ṅ⃛ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Aksara | ꦏ꦳ | ꦒ꦳ | ꦢ꦳ | ꦗ꦳ | ꦥ꦳ | ꦮ꦳ | ꦱ꦳ | ꦰ꦳ | ꦯ꦳ | ꦲ꦳ | ꦝ꦳ | ꦡ꦳ | ꦣ꦳ | ꦑ꦳ | ꦔ꦳ |
| PUJL | kh | gh | dz | z | f | v | ts | sh | sy | ḥ | (dh) | (th) | zh | x | ‘ |

PUJL writes ض and ط as dh and th, like ꦝ and ꦛ (*afdhal*, *Thalib*, p. 68), so
jv-Latn-t-jv-latn-m0-jgst cannot tell them apart and writes ḍ, ṭ.

The letters JGST does not otherwise use are rekan with no mark: f ꦥ꦳, v ꦮ꦳, z ꦗ꦳, x ꦑ꦳, and
‘ain as ʿ, or ‘ ’ ' between letters, or ‘ before one, ꦔ꦳; and KAJ's dz ꦢ꦳ and zh ꦣ꦳.

## Where KAJ disagrees with itself

Where KAJ says two things, this transform follows the rule with a principle behind it, and reads
the other spelling too where it can mean nothing else. Each is listed here to be checked.

- **ḳ g̣ ṣ ś: murda or rekan?** The JGST table gives them to ꦑ ꦓ ꦰ ꦯ (pp. iii-v), and so do the
  murda examples (p. 5: *ḳaŋjěŋ śunan ḳuduś/* ꦑꦁꦗꦼꦁꦯꦸꦤꦤ꧀ꦑꦸꦢꦸꦯ꧀). The rekan table (p. 8)
  gives the same letters to ꦏ꦳ ꦒ꦳ ꦰ꦳ ꦯ꦳ (*ḳutbaḥ*, *g̣afuṙ*, *ṣabaṙ*, *śarat/*), and writes ꦲ꦳
  and ꦡ꦳ as plain *ha* and *tha*. **Followed:** the table, one letter to one aksara; rekan take
  U+20DB (above). Settled: JGST's dotted letters are the aspirates, and p. 8 is not followed.
- **ꦉꦴ: ṛě or ṛö?** The table prints *ṛě* (p. ii), the Simplified section *ṛö* (p. 7, *ṛöŋö*).
  **Followed:** ṛö, as ꦉ + ꦴ is ṛ + tarung, like ě + tarung = ö, and as the same table writes
  ꦋ *ḷö*. ṛě is read as ṛö. *Check:* p. ii.
- **taman ṣari (p. 5).** The example in the ta murda row has no ta murda (ꦠꦩꦤ꧀ꦯꦫꦶ), and its
  JGST writes the sa murda ꦯ as *ṣ*, which the table gives to ꦰ. **Followed:** the table, ꦯ = ś.
  *Check:* whether the row meant ꦡꦩꦤ꧀ꦯꦫꦶ, *thaman śari*.
- **j̣a.** Not a disagreement in print: the table and p. 5 put the dot under the j (*j̣a*,
  *ḅudi haṙj̣a*, *g̣uśthi j̣aya*), but the PDF's text layer moves it to the a (*jạ*), which is what
  a copy-paste from KAJ gives. **Followed:** j̣; jạ and jh are read too.

## Pasangan shapes in the Traditional system

The Traditional system gives some pasangan shapes to other letters than Simplified does (KAJ
pp. 129-132). The encoding is by letter, as here, but the shapes depend on the system:

| Letter | Simplified pasangan | Traditional pasangan |
|---|---|---|
| ꦱ sa | the familiar sa pasangan | an older shape, like a suku with pa (KAJ's text layer types it ꦸꦥ) |
| ꦰ ṣa | — | the familiar sa pasangan: *paksa* ꦥꦏ꧀ꦰ (p. 129) |
| ꦧ ba | the familiar ba pasangan | a small ꦧ: *ramba* ꦫꦩ꧀ꦧ (p. 98), *mbuwang* (p. 101) |
| ꦨ ḅa | a small ꦨ, a new form | the familiar ba pasangan (p. 132) |
| ꦚ ña | the familiar nya pasangan | a small ꦚ |
| ꦯ śa | — | a small ꦯ |

So the same shape under a letter is ꦱ to a Simplified reader and ꦰ to a Traditional one, and
likewise ꦧ and ꦨ. A Simplified font shows this transform's ꦏ꧀ꦰ and ꦩ꧀ꦧ in Simplified shapes,
and text keyed from a Traditional page by shape gets ꦱ for ꦰ and ꦨ for ꦧ. Traditional text needs
a font with the Traditional pasangan.

## Choices to review

- **ZWNJ after a visible pangkon.** Unicode needs it to keep pangkon + consonant from forming a
  pasangan. KAJ's printed pages cannot show it either way.
- **Pangrangkep.** KAJ's table gives "2" for both pangrangkep and the digit 2. Here 2 is
  pangrangkep straight after a letter, and a digit elsewhere.
