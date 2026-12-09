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
| k ḳ q g g̣ ṅ c c̣ j jh (KAJ: jạ) jñ ñ | ꦏ ꦑ ꦐ ꦒ ꦓ ꦔ ꦕ ꦖ ꦗ ꦙ ꦘ ꦚ | |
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
no case). KAJ prints ṛě for ꦉꦴ in the table (p. ii) and ṛö in the text; both are read.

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

KAJ's JGST table gives the cecak telu (U+A9B3) no Latin of its own (p. vi), so a rekan would be
written like the letter that bears it: ꦏ꦳ like ꦏ, ꦯ꦳ like ꦯ. Here the cecak telu has a Latin of
its own, U+20DB COMBINING THREE DOTS ABOVE, written after the letter. It is not in KAJ. The cecak
telu itself, ꦳, is read the same way. The rekan are those of KAJ's Traditional table (p. 68).

| JGST | k⃛ | g⃛ | d⃛ | j⃛ | p⃛ | w⃛ | s⃛ | ṣ⃛ | ś⃛ | h⃛ | ḍ⃛ | th⃛ | dh⃛ | ḳ⃛ | ṅ⃛ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Aksara | ꦏ꦳ | ꦒ꦳ | ꦢ꦳ | ꦗ꦳ | ꦥ꦳ | ꦮ꦳ | ꦱ꦳ | ꦰ꦳ | ꦯ꦳ | ꦲ꦳ | ꦝ꦳ | ꦡ꦳ | ꦣ꦳ | ꦑ꦳ | ꦔ꦳ |
| PUJL | kh | gh | dz | z | f | v | ts | sh | sy | ḥ | (dh) | (th) | zh | x | ‘ |

PUJL writes ض and ط as dh and th, like ꦝ and ꦛ (*afdhal*, *Thalib*, p. 68), so
jv-Latn-t-jv-latn-m0-jgst cannot tell them apart and writes ḍ, ṭ.

The letters JGST does not otherwise use are rekan with no mark: f ꦥ꦳, v ꦮ꦳, z ꦗ꦳, x ꦑ꦳, and
‘ain as ʿ, or ‘ ’ ' between letters, ꦔ꦳.

## Choices to review

- **ZWNJ after a visible pangkon.** Unicode needs it to keep pangkon + consonant from forming a
  pasangan. KAJ's printed pages cannot show it either way.
- **jạ.** KAJ marks ja mahaprana with a dot under its vowel (*jạ*, p. ii). It is read, and so is
  *jh*, which fits ṭh ḍh th dh.
- **Pangrangkep.** KAJ's table gives "2" for both pangrangkep and the digit 2. Here 2 is
  pangrangkep straight after a letter, and a digit elsewhere.
