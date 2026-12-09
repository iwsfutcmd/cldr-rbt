# jv-Java-t-jv-latn: Javanese, Latin → aksara Jawa

Converts Javanese written in Latin script (`jv-Latn`) into Javanese script (`jv-Java`).

## Source

Tim Penyusun. *Pedoman Penulisan Aksara Jawa*. Yogyakarta: Yayasan Pustaka Nusatama, 1995;
revised edition 1996; 3rd printing 2003. ISBN 979-8628-00-4. Adopted on 22 October 1996 by the
governors of DIY, Central Java and East Java for use in all three provinces. Section numbers in
the rules and below (I.A, II.B.4 …) are the Pedoman's own.

The Pedoman governs both sides: the Latin it expects as input (the Latin spellings in its examples)
and the aksara Jawa it prescribes as output. Every expected form in the test data was checked
against the Pedoman's printed examples.

## Input

Latin Javanese as the Pedoman writes it.

| Latin | Aksara | Notes |
|---|---|---|
| a | (inherent vowel) | whether said [a] or [ɔ]: *kandha*, *lara* (IV.A.3) |
| i, u | ꦶ wulu, ꦸ suku | |
| e | ꦼ pepet | also ê ě ĕ ə |
| é, è | ꦺ taling | |
| o | ꦺꦴ taling tarung | |
| h n c r k d t s w l p dh j y ny m g b th ng | ꦲ ꦤ ꦕ ꦫ ꦏ ꦢ ꦠ ꦱ ꦮ ꦭ ꦥ ꦝ ꦗ ꦪ ꦚ ꦩ ꦒ ꦧ ꦛ ꦔ | carakan (I.A) |
| kh, dz, f/v, z, gh | ꦏ꦳ ꦢ꦳ ꦥ꦳ ꦗ꦳ ꦒ꦳ | rekan (I.D) |
| q, x | as k, ks | not in the Pedoman |
| ḍ ṭ ñ ṅ ŋ | as dh th ny ng ng | scholarly spellings |

Other diacritics on Latin letters are dropped (å → a, ô → o). Case is ignored.

## What it does

- **Syllables with no consonant** are written with ha: *abang* ꦲꦧꦁ, *baé* ꦧꦲꦺ, *Kyai*
  ꦏꦾꦲꦶ, *mau* ꦩꦲꦸ (I.A; the Pedoman's own examples use ha in these words).
- **Closing h, r, ng** take wignyan ꦃ, layar ꦂ, cecak ꦁ (II.B.1-3); every other closing
  consonant takes pasangan before a consonant, within a word or across one, and pangkon ꧀
  otherwise (II.B.4). A word-final consonant before a vowel-initial word takes pasangan ha:
  *mangan ati* ꦩꦔꦤ꧀ꦲꦠꦶ (IV.B.9).
- **re, le** are pa cerek ꦉ and nga lelet ꦊ (II.A.2b). After a dead consonant they are
  pasangan pa cerek (`꧀ꦉ`) and pasangan la with pepet (`꧀ꦭꦼ`), as in the Pedoman's
  *remed-remeden bèn remuk* and *salak sepet lan pelem legi*.
- **Clusters** within a word: Cr takes cakra ꦿ, Cre keret ꦽ (III.1-2), Cy péngkal ꦾ (III.3),
  Cw and Cl panjingan, i.e. pasangan wa and la (III.4-5). Across a word boundary r and y take
  their ordinary pasangan.
- **No third tier**: when a dead consonant would stack a pasangan on a pasangan or panjingan, it
  takes a visible pangkon instead, encoded as pangkon + U+200C ZERO WIDTH NON-JOINER: *benik
  klambi* ꦧꦼꦤꦶꦏ꧀‌ꦏ꧀ꦭꦩ꧀ꦧꦶ (II.B.4c). Pasangan ha, sa and pa stand beside the line,
  not under it, so they do not count as a tier; cakra and péngkal do not either (*sambel trasi*
  ꦱꦩ꧀ꦧꦼꦭ꧀ꦠꦿꦱꦶ).
- **A word-initial nasal before a stop** is written with ha: *ndadi* ꦲꦤ꧀ꦢꦢꦶ, *mbuwang*
  ꦲꦩ꧀ꦧꦸꦮꦁ, *nggawa* ꦲꦁꦒꦮ (IV.B.6). Before r l w y it is an onset cluster: *mlaku*
  ꦩ꧀ꦭꦏꦸ, *ngrungu* ꦔꦿꦸꦔꦸ.
- **Spaces between words are dropped**: aksara Jawa is written without them. A hyphen between
  letters (*arek-arek*) counts as a space. Spaces next to punctuation and numbers are kept, which
  also leaves the line-breaking opportunities there.
- **Punctuation** (V): `,` `;` → pada lingsa ꧈; `.` `?` `!` → pada lungsi ꧉; `:` and quotation
  marks → pada pangkat ꧇. After pangkon a comma is dropped, since pangkon does lingsa's work, and
  a full stop becomes pada lingsa (II.B.4b; *…dolanan ijèn.* ends ꦤ꧀꧈). A comma or full stop
  next to a quotation mark merges into the pangkat.
- **Numbers** (IV.D): Javanese digits between pada pangkat: *42* ꧇꧔꧒꧇. A `.` or `,`
  followed by three digits is a thousands separator and is dropped (*325.000* ꧇꧓꧒꧕꧐꧐꧐꧇);
  between other digits it becomes pada lingsa (*8.45* ꧇꧘꧈꧔꧕꧇). A comma right after a
  number is dropped.
- **Single-letter abbreviations** (V.C.3): the letter's syllable and pada lingsa: *R.M. Sularta*
  ꦫ꧈ꦩ꧈ ꦱꦸꦭꦂꦠ.

## What it cannot know

These depend on what a word is or where it comes from, which the Latin does not show.

| Pedoman | Here | Example |
|---|---|---|
| Aksara murda may be used for names, titles and places (I.B). | Not used. | *Sumini*: ꦱꦸꦩꦶꦤꦶ, not ꦯꦸꦩꦶꦤꦶ |
| Aksara swara write vowel-initial syllables of loanwords (I.C, VI.1-8). | ha + vowel sign. | *Allah*: ꦲꦭ꧀ꦭꦃ, not ꦄꦭ꧀ꦭꦃ; *aula*: ꦲꦲꦸꦭ, not ꦄꦈꦭ |
| A consonant before a suffix vowel is doubled (IV.B.1); -i and -ana bring a doubled na (IV.B.2). | Not doubled. | *adusana*: ꦲꦢꦸꦱꦤ, not ꦲꦢꦸꦱ꧀ꦱꦤ |
| nc, nj may be written with na or nya (IV.A.3 note 2). | na, the Pedoman's choice to match the Latin. | *kanca*: ꦏꦤ꧀ꦕ (also ꦏꦚ꧀ꦕ) |
| Foreign words not yet absorbed stay in Latin (VI, VI.9); so do most abbreviations (IV.C). | Not recognized; written in aksara. | *PT* → ꦥ꧀ꦠ꧀ |
| Plain *e* in a loan is often [e] (*maestro*, *stereo*). | Read as pepet. | |

Two more limits come from the Latin orthography itself:

- Much Latin Javanese writes plain *e* for both pepet and taling. Only é/è are read as taling, so
  text without them comes out with pepet throughout.
- Medial *ng* before r, l, w or y closes its syllable (cecak), as in most words; a word where it
  begins the next syllable (*pangrungu*) comes out with cecak too.

## Possible variants

Each would be a separate transform with a variant subtag (`-m0-…`): aksara murda for capitalized
words; aksara swara for capitalized vowel-initial words; nya before c and j; word spaces kept
(U+0020 or U+200B) for text that needs them.
