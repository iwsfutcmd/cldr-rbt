# jv-Java-t-jv-latn: Javanese, Latin → aksara Jawa

Converts Javanese written in Latin script (`jv-Latn`) into Javanese script (`jv-Java`).

## Sources

1. Tim Kongres Aksara Jawa I Yogyakarta. *Tata Tulis Aksara Jawa: Simplified dan Tradisional*.
   Yogyakarta: Dinas Kebudayaan (Kundha Kabudayan) Daerah Istimewa Yogyakarta, 2021. It records the
   decisions of the first Kongres Aksara Jawa (2021) and is the current standard. This transform
   follows its **Simplified** (*prasajan*) system: the 20 carakan with pasangan, the swara, rekan
   and sandhangan. The *Tradisional* system covers older conventions. Page numbers ("p. 7") in the
   rules, the tests and below are KAJ's printed pages. The PDF has no page labels, so a viewer shows PDF pages: PDF page = printed page + 15 (p. 98 is PDF page 113), and the front matter's pp. i-ix are PDF pages 7-15.
2. Tim Penyusun. *Pedoman Penulisan Aksara Jawa*. Yogyakarta: Yayasan Pustaka Nusatama, 1996;
   3rd printing 2003. ISBN 979-8628-00-4. This is the earlier provincial standard, which KAJ mostly
   keeps. It is followed where KAJ is silent, and section numbers (II.B.4 …) are its own.

KAJ governs both sides: the input is its Latin (PUJL, the general Latin spelling) and the output is
its aksara. Expected forms in the test data were checked against KAJ's printed examples, on page
images rather than the PDF's text layer. The text layer drops pasangan viramas and puts taling
before its consonant.

## Input

Latin Javanese in KAJ's PUJL spelling.

| Latin | Aksara | Notes |
|---|---|---|
| a | (inherent vowel) | whether said [a] or [ɔ]: *kandha*, *lara* (p. 9) |
| i, u | ꦶ wulu, ꦸ suku | |
| e | ꦼ pepet | also ě ĕ ə, and ê as in the Dutch-era spelling (*Sêrat*) |
| é, è | ꦺ taling | |
| o | ꦺꦴ taling tarung | |
| h n c r k d t s w l p dh j y ny m g b th ng | ꦲ ꦤ ꦕ ꦫ ꦏ ꦢ ꦠ ꦱ ꦮ ꦭ ꦥ ꦝ ꦗ ꦪ ꦚ ꦩ ꦒ ꦧ ꦛ ꦔ | carakan (pp. 1-2) |
| kh q ḥ dz z ʿ gh f v ts sh sy zh x | ꦏ꦳ ꦐ ꦲ꦳ ꦢ꦳ ꦗ꦳ ꦔ꦳ ꦒ꦳ ꦥ꦳ ꦮ꦳ ꦱ꦳ ꦰ꦳ ꦯ꦳ ꦝ꦳ ꦑ꦳ | rekan (p. 8); ‘ain also as ‘ ’ ' ʼ between letters (*Jum'at*), or ‘ before one (*‘idul*) |
| ḍ ṭ ñ ṅ ŋ ṣ | as dh th ny ng ng sh | scholarly spellings |

Other diacritics on Latin letters are dropped (å → a, ô → o). Case decides one thing only, aksara
swara (below).

## What it does

- **Aksara swara** (pp. 6-7, 25). KAJ writes the vowel-initial syllables of names and loanwords
  with swara (*Abdul*, *Islam*, *Allah*), and those of native words with ha (*aku*, *iki*).
  Here, a vowel-initial word that is capitalized and comes after another word, a comma or a
  hyphen begins with swara ꦄ ꦆ ꦈ ꦌ ꦎ, and with ꦄꦼ for pepet. It takes pasangan like any
  other letter: *ngajak Abdul* ꦔꦗꦏ꧀ꦄꦧ꧀ꦢꦸꦭ꧀, *agama Islam* ꦲꦒꦩꦆꦱ꧀ꦭꦩ꧀, *kertas Emas*
  ꦏꦼꦂꦠꦱ꧀ꦄꦼꦩꦱ꧀. Every other vowel with no consonant before it is written with ha. This
  includes the first word of a sentence, which is capitalized whatever it is (*Aku mangan sega*
  ꦲꦏꦸꦩꦔꦤ꧀ꦱꦼꦒ).
  **`ˆ` before a vowel asks for swara** wherever it stands, for text from a converter that knows
  the word: *ˆAllah* ꦄꦭ꧀ꦭꦃ, *maˆaf* ꦩꦄꦥ꦳꧀, *pakˆali* ꦥꦏ꧀ꦄꦭꦶ. The mark is U+02C6 MODIFIER LETTER
  CIRCUMFLEX ACCENT: it does not occur in Latin Javanese, and as a letter (Lm) it keeps the word
  one word for word segmentation, which `^` would split. `^` is read the same, for typing by hand.
  The apostrophe, U+02BC included, already means ‘ain (*Jumʼat*).
- **Murda where a converter asks for it** (pp. 4-5). KAJ's murda are na ka ta sa pa nya ga ba ca
  ja ra (ꦟ ꦑ ꦡ ꦯ ꦦ ꦘ ꦓ ꦨ ꦖ ꦙ ꦬ), used, if at all, for the name of God and for people, places and
  things held in honour (p. 4, c), and for an ordinary person's name only on its first letter
  that has one (p. 4, d). Never required (p. 5, f). Which name is which the Latin cannot say, so
  two marks ask for it, as ˆ does for swara:
  - **`ʺ` (U+02BA MODIFIER LETTER DOUBLE PRIME) before a revered name**: every letter of the word
    that has a murda, closing a syllable too (p. 5, e): *ʺPaku ʺAlam* ꦦꦑꦸꦄꦭꦩ꧀, *ʺGusti ʺHayu*
    ꦓꦸꦯ꧀ꦡꦶꦲꦪꦸ, *ʺRadèn* ꦬꦢꦺꦟ꧀.
  - **`ʹ` (U+02B9 MODIFIER LETTER PRIME) before an ordinary person's name**: the first such letter
    in the word, or none: *ʹBudi Harja* ꦨꦸꦢꦶꦲꦂꦗ, *ʹWahyu* ꦮꦃꦪꦸ. Put it on the word of the name
    that is to carry the murda.

  Not ng, nor the letters of th dh and the rekan kh gh sh sy zh ts; ra only starting a syllable,
  not as cakra, layar or pa cerek (*ʺPrabawa* ꦦꦿꦨꦮ). Both marks are letters (Lm), so the word
  stays one word, and neither occurs in Latin Javanese. The reverse transforms read murda as the
  plain letter, so these do not round-trip.
- **Two vowels in a word** (pp. 58-62):
  - aa takes swara: *maaf* ꦩꦄꦥ꦳꧀, *taat*.
  - u after e or é takes swara: *néutron* ꦤꦺꦈꦠꦿꦺꦴꦤ꧀.
  - After i, e or é a glide ya comes in: *sosial* ꦱꦺꦴꦱꦶꦪꦭ꧀, *pasièn*, *géografi*.
  - After u or o a glide wa comes in: *kualitas* ꦏꦸꦮꦭꦶꦠꦱ꧀, *kuitansi*.
  - After a, ha: *baé* ꦧꦲꦺ, *saiki*, *mau*. A loan's or name's vowel after a takes swara where a
    converter asks with ˆ (*baˆit* ꦧꦆꦠ꧀), and ai or au dirga mure where it writes **ꜽ or ꜷ**
    (U+A73D, U+A737, as in JGST; ꜹ too): *santꜽ* ꦱꦤ꧀ꦠꦻ, *tꜷlan* ꦠꦻꦴꦭꦤ꧀, *ꜽpon* ꦍꦥꦺꦴꦤ꧀
    (p. 74). The reverse transforms read these as plain ai and au, so they do not round-trip.
  - The same after the swara of a capitalized word: *Bu Aan* ꦧꦸꦄꦄꦤ꧀, *Bu Ian* ꦧꦸꦆꦪꦤ꧀.
- **Closing h, r, ng** take wignyan ꦃ, layar ꦂ and cecak ꦁ (p. 2). Every other closing
  consonant takes pasangan before a consonant or swara, within a word or across one, and pangkon ꧀
  otherwise. A word-final consonant before a vowel-initial word takes pasangan ha: *mangan ati*
  ꦩꦔꦤ꧀ꦲꦠꦶ.
- **re and le** are pa cerek ꦉ and nga lelet ꦊ. After a dead consonant, re is pasangan pa cerek
  (`꧀ꦉ`). For le, KAJ distinguishes (p. 7, note b): within a word it is pasangan la with pepet
  (`꧀ꦭꦼ`), and across words it is pasangan nga lelet (`꧀ꦊ`). So *pelem legi* is ꦥꦼꦊꦩ꧀ꦊꦒꦶ and
  *legeg-legeg* is ꦊꦒꦼꦒ꧀ꦊꦒꦼꦒ꧀. The 1996 Pedoman used `꧀ꦭꦼ` in both places.
- **Clusters** within a word:
  - Cr takes cakra ꦿ (*krasa*).
  - Cre takes keret ꦽ (*prelu*, *krelip*).
  - Cy takes pengkal ꦾ (*setya*).
  - Cw and Cl take panjingan, i.e. pasangan wa and la.

  Across a word boundary, r and y take their ordinary pasangan.
- **No third tier**. When a dead consonant would stack a pasangan on a pasangan or panjingan, it
  takes a visible pangkon instead: *benik klambi* ꦧꦼꦤꦶꦏ꧀‌ꦏ꧀ꦭꦩ꧀ꦧꦶ. This is encoded as
  pangkon + U+200C ZERO WIDTH NON-JOINER. Pasangan ha, sa and pa stand beside the line, not under
  it, so they do not count as a tier, and neither do the rekan made from them. Cakra and pengkal
  do not count either.
- **A word-initial nasal before a stop** is written with ha (p. 40): *ndadi* ꦲꦤ꧀ꦢꦢꦶ, *mbuwang*
  ꦲꦩ꧀ꦧꦸꦮꦁ. Before r, l, w or y it is an onset cluster: *ngrusak* ꦔꦿꦸꦱꦏ꧀, *mlaku* ꦩ꧀ꦭꦏꦸ.
- **nc, nj** are written with na (p. 38): *kanca* ꦏꦤ꧀ꦕ. KAJ lists nya there as wrong.
- **Spaces between words are dropped**, since aksara Jawa is written without them. A hyphen
  between letters (*arek-arek*) counts as a space. Spaces next to pada and numbers are kept. KAJ's
  examples differ on this (p. 30), and keeping them also keeps line-breaking opportunities there.
- **Pangkon as punctuation** (p. 24). After a dead consonant a comma is dropped, with no space
  after it, because pangkon does lingsa's work: *bapak, ibu* ꦧꦥꦏ꧀‌ꦲꦶꦧꦸ. A letter after
  that pangkon gets ZWNJ (U+200C) before it, so that fonts show the pangkon and do not make a
  pasangan of the letter. A full stop becomes pada lingsa: *bapak.* ꦧꦥꦏ꧀꧈.
- **Other punctuation** (pp. 29-31):
  - `,` and `;` → pada lingsa ꧈.
  - `.`, `?` and `!` → pada lungsi ꧉.
  - `:` and double quotation marks → pada pangkat ꧇: *Dhèwèké kandha, “Ora sida”.* ꦝꦺꦮꦺꦏꦺꦏꦤ꧀ꦝ꧇ꦲꦺꦴꦫꦱꦶꦢ꧇꧉.
    A comma or full stop next to a quotation mark merges into the pangkat.
  - Single quotation marks ‘ ’ and `'` → pada piseleh ꧌ ꧍ (p. 33), with no space next to them:
    *Tembung ‘sega’ iku* ꦠꦼꦩ꧀ꦧꦸꦁ꧌ꦱꦼꦒ꧍ꦲꦶꦏꦸ, *'Aku mangan' jaré* ꧌ꦲꦏꦸꦩꦔꦤ꧀꧍ꦗꦫꦺ. ‘ and `'` where a word
    starts open a quotation when a closing ’ or `'` (one not before a letter) follows on the line.
    Otherwise ‘ before a letter is ‘ain (*‘idul* ꦔ꦳ꦶꦢꦸꦭ꧀, p. 8), as are ‘ ’ `'` between letters,
    inside a quotation too (*‘Jum'at iku’* ꧌ꦗꦸꦩ꧀ꦔ꦳ꦠ꧀ꦲꦶꦏꦸ꧍).
- **Pangrangkep** (p. 34): 2 or ² after a letter is ꧏ: *pirang2* ꦥꦶꦫꦁꧏ.
- **Numbers** (pp. 27-28) are Javanese digits between pada pangkat: *42* ꧇꧔꧒꧇.
  - A `.` or `,` followed by three digits is a thousands separator and is dropped: *10.000*
    ꧇꧑꧐꧐꧐꧐꧇.
  - Between other digits it becomes pada lingsa: *0,5* ꧇꧐꧈꧕꧇, *8.45* ꧇꧘꧈꧔꧕꧇.
- **Single-letter abbreviations** (pp. 30, 63) are written as the letter's syllable and pada
  lingsa: *R.M. Sularta* ꦫ꧈ꦩ꧈ ꦱꦸꦭꦂꦠ. A capital vowel is its swara, as in KAJ's *UGM*
  ꦈ꧈ꦒꦺ꧈ꦌꦩ꧀꧈ (p. 63): *R.A. Kartini* ꦫ꧈ꦄ꧈ ꦏꦂꦠꦶꦤꦶ. E is ꦌ, the letter's name.

## What it cannot know

These depend on what a word is or where it comes from, which the Latin does not show.

| KAJ | Here | Example |
|---|---|---|
| Swara for vowel-initial names and loans, wherever they stand (pp. 6-7). | Only for capitalized words that are not first in a sentence; otherwise ha. | sentence-initial *Allah*: ꦲꦭ꧀ꦭꦃ, not ꦄꦭ꧀ꦭꦃ; *idul qurban*: ꦲꦶꦢꦸꦭ꧀…, not ꦆꦢꦸꦭ꧀… |
| Dirga for long vowels and diphthongs in loans: ꦍ, ꦎꦴ, muré ꦻ, raswadi ꦴ … (pp. 7, 58-62). | Not used; the Latin does not mark them. | *santai*: ꦱꦤ꧀ꦠꦲꦶ, not ꦱꦤ꧀ꦠꦻ; *aurat*: ꦲꦲꦸꦫꦠ꧀ |
| Swara for some vowel pairs in loans, glides in others (*soal* vs *sempoa*, *piala* with ha). | One choice per pair, as above. | *soal*: ꦱꦺꦴꦮꦭ꧀ |
| Murda for names held in honour (optional, pp. 4-5). | Only where `ʺ` or `ʹ` asks for it. | *Paku Alam*: ꦥꦏꦸꦄꦭꦩ꧀; *ʺPaku ʺAlam*: ꦦꦑꦸꦄꦭꦩ꧀ |
| A consonant before a vowel-initial suffix is doubled (pp. 44-47): *tinulisan* ꦠꦶꦤꦸꦭꦶꦱ꧀ꦱꦤ꧀. Not inside a root (p. 51). | Not doubled. | *golèkana*: no ꦏ꧀ꦏ |
| Foreign abbreviations by pronunciation (*SMP* ꦌꦱ꧀꧈ꦌꦩ꧀꧈ꦥꦺ꧉, p. 30). | Not recognized. | |
| Rekan dla ꦭ꦳ and tha ꦡ꦳ (for ض ط). | dl and th are native Javanese here: *ndlosor*, *thithik*. | |
| sh, ts and sy are always rekan. | The same, so a name with s + h such as *Mashuri* comes out with ꦰ꦳. | |

Two more limits come from Latin spelling itself:

- ‘ is both ‘ain and an opening quotation mark. A ‘ain word (*‘idul*) with a closing quotation
  mark later on the same line is read as a quotation.

- Much Latin Javanese writes plain *e* for both pepet and taling. Only é and è are read as taling,
  so text without them comes out with pepet throughout.
- Medial *ng* before r, l, w or y closes its syllable (cecak), as in most words. A word where it
  begins the next syllable (*pangrungu*) comes out with cecak too.

## Where KAJ disagrees with itself

- **Which letters of a revered name take murda.** P. 4 (c) does not say. Most of the examples on
  p. 5 put murda on every letter that has one (JGST *ṇaḅi ṇuḥ*, *p̣aḳu alam*, *g̣uśthi hayu*,
  *ṟadèṇ*), but some leave one out: *ḳaŋjěŋ* with plain ja, *śunan* with plain na (where
  *ḳuduś* has sa murda closing its syllable), *śaṟaḅayan* with a plain final na,
  *c̣aṇḍŕakiṟaṇa* with plain ka, *ṟaḥmat* with plain ta. **Followed:** every letter (`ʺ`), the
  pattern of most examples; a converter that knows a name's own spelling can give it in JGST.

- **Quotation marks.** KAJ gives three: pada adeg ꧊ is "tanda petik", used in pairs for speech,
  quotations, phrases or words (p. 29); pada pangkat ꧇ encloses direct speech, with the example
  *Dhèwèké kandha, “Ora sida”* ꦝꦺꦮꦺꦏꦺꦏꦤ꧀ꦝ꧇ꦲꦺꦴꦫꦱꦶꦢ꧇꧉ (p. 31); pada piseleh ꧌ ꧍ enclose a word, "like
  quotation marks around a word, phrase or sentence" (p. 33). **Followed:** pangkat for double
  quotation marks and piseleh for single ones, the two with examples; the reverse transforms read
  ꧊ as a quotation mark too. **Check:** whether dialogue should be ꧊ instead.
- **The end of an abbreviation.** KAJ's tables end *SMP* and *P.K.S.* with pada lungsi
  (ꦌꦱ꧀꧈ꦌꦩ꧀꧈ꦥꦺ꧉, ꦥ꧈ꦏ꧈ꦱ꧉) and *UGM* with pada lingsa (ꦈ꧈ꦒꦺ꧈ꦌꦩ꧀꧈, p. 63); p. 30 puts lingsa
  "at the end of abbreviations". **Followed:** pada lingsa after every letter (p. 30); the reverse
  transforms read either. **Check:** whether the lungsi in the tables is only the end of a sentence.

## Encoding: dha

KAJ's tables (pp. 1-2, and the transliteration table in its front matter) put carakan **dha** at
U+A9A3 JAVANESE LETTER DA MAHAPRANA ꦣ, and its pasangan at U+A99D ꦝ. Its own text follows that
split: pokok dha is A9A3 and pasangan dha is A99D. This is a font's way of storing the two forms
under separate code points. In Unicode the pasangan is pangkon + the letter itself, and Unicode
text, keyboards, fonts and the 1996 Pedoman's practice all use U+A99D for dha. This transform
writes **ꦝ U+A99D** throughout, and also for KAJ's zha (ꦝ꦳ where KAJ has ꦣ꦳). Ta murda ꦡ and
the other mahaprana letters are not affected.

## Possible variants

Each would be a separate transform with a variant subtag (`-m0-…`):

- aksara murda for capitalized words;
- swara for every vowel-initial capitalized word, including the first in a sentence;
- pada adeg-adeg ꧋ at the start of each paragraph, as KAJ's example sentences have it (p. 29);
- word spaces kept (U+0020 or U+200B) for text that needs them.
