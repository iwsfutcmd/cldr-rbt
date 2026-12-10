# jv-Latn-t-jv-latn-m0-jgst: Javanese, PUJL → JGST (Traditional)

Converts Javanese in everyday Latin (PUJL) into JGST, the letter-for-letter Latin of
*Tata Tulis Aksara Jawa*. It spells as KAJ's **Traditional** (*tradisional*) system does, so the
JGST shows every choice that system makes. [jv-Java-t-jv-latn-m0-jgst](jv-Java-t-jv-latn-m0-jgst.md)
then writes it in aksara. Chained, they turn everyday Latin into Traditional aksara:

```
jv-Latn-t-jv-latn-m0-jgst ; jv-Java-t-jv-latn-m0-jgst
```

*bangkit* → *baṅkit* → ꦧꦔ꧀ꦏꦶꦠ꧀, *karsa* → *kaṙṣa* → ꦏꦂꦰ, *kanthil* → *kaṇṭil* → ꦏꦟ꧀ꦛꦶꦭ꧀.

For the Simplified system, use [jv-Java-t-jv-latn](jv-Java-t-jv-latn.md).

## Source

Tim Kongres Aksara Jawa I Yogyakarta. *Tata Tulis Aksara Jawa: Simplified dan Tradisional*.
Yogyakarta: Dinas Kebudayaan (Kundha Kabudayan) DIY, 2021 (KAJ): its Traditional system and BAB II.
Page numbers below are KAJ's printed pages. The PDF has no page labels, so a viewer shows PDF pages: PDF page = printed page + 15 (p. 98 is PDF page 113), and the front matter's pp. i-ix are PDF pages 7-15. KAJ prints
Traditional examples in aksara and PUJL, not JGST. The test data has 158 of them, and the chain of
the two transforms gives KAJ's own aksara for each, as checked on page images. The expected JGST is
the JGST that gives it.

## What it does

| | PUJL | JGST | Aksara | KAJ |
|---|---|---|---|---|
| Wignyan only at the end of a word; inside one, ha takes a pasangan | gajah, mahkota | gajaḥ, mahkota | ꦒꦗꦃ, ꦩꦲ꧀ꦏꦺꦴꦠ | p. 84 |
| Cecak only at the end of a word | kacang, bangkit | kacaŋ, baṅkit | ꦏꦕꦁ, ꦧꦔ꧀ꦏꦶꦠ꧀ | p. 85 |
| Layar inside a word: the next letter doubled… | karma, parkir, perlu | kaṙmma, paṙkkiṙ, pěṙllu | ꦏꦂꦩ꧀ꦩ, ꦥꦂꦏ꧀ꦏꦶꦂ, ꦥꦼꦂꦭ꧀ꦭꦸ | pp. 84, 98 |
| …or mahaprana: sa → ṣa, na → ṇa, ya → ya with pengkal | karsa, warna, sakarya | kaṙṣa, waṙṇa, sakaṙyỿa | ꦏꦂꦰ, ꦮꦂꦟ, ꦱꦏꦂꦪꦾ | pp. 70, 84, 97 |
| …but not before ha, nga, nya, or closing a word | dirham, kernya, smart | diṙham, kěṙña, smaṙt | ꦢꦶꦂꦲꦩ꧀, ꦏꦼꦂꦚ, ꦱ꧀ꦩꦂꦠ꧀ | pp. 84, 127 |
| A rekan is doubled like its letter, so not ‘ain or ḥ (written on nga and ha); KAJ has no example | parfum, Al-Qur'an, marḥum | paṙffum, hal-quṙʿan, maṙh̤um | ꦥꦂꦥ꦳꧀ꦥ꦳ꦸꦩ꧀, ꦲꦭ꧀ꦐꦸꦂꦔ꦳ꦤ꧀, ꦩꦂꦲ꦳ꦸꦩ꧀ | p. 84 |
| n before c j → ña; before ṭ ḍ (PUJL th dh) → ṇa | kanca, kendhil | kañca, kěṇḍil | ꦏꦚ꧀ꦕ, ꦏꦼꦟ꧀ꦝꦶꦭ꧀ | pp. 98, 128 |
| s before c j → śa; before ṭ ḍ k → ṣa | pascima, pesthi, miskin | paścima, pěṣṭi, miṣkin | ꦥꦯ꧀ꦕꦶꦩ, ꦥꦼꦰ꧀ꦛꦶ, ꦩꦶꦰ꧀ꦏꦶꦤ꧀ | pp. 125, 128-129 |
| k + s in a word → kṣa; across words, plain | paksa, Pak Salim | pakṣa, pak salim | ꦥꦏ꧀ꦰ, ꦥꦏ꧀ꦱꦭꦶꦩ꧀ | pp. 126, 129 |
| PUJL dh th are ḍa ṭa (ꦝ ꦛ), not dha tha (ꦣ ꦡ) | dhuwit, thithik | ḍuwit, ṭiṭik | ꦝꦸꦮꦶꦠ꧀, ꦛꦶꦛꦶꦏ꧀ | p. 129 |
| ha starting a word, and between a, o and a vowel | ana, taun, hoaks | hana, tahun, hohakṣ | ꦲꦤ, ꦠꦲꦸꦤ꧀, ꦲꦺꦴꦲꦏ꧀ꦰ꧀ | pp. 124-127 |
| ya after i e é, wa after u | biologi, buat | biyologi, buwat | ꦧꦶꦪꦺꦴꦭꦺꦴꦒꦶ, ꦧꦸꦮꦠ꧀ | p. 128 |
| A nasal prefix that does not fuse takes ha | ndadi, mbuwang | handadi, hambuwaŋ | ꦲꦤ꧀ꦢꦢꦶ, ꦲꦩ꧀ꦧꦸꦮꦁ | p. 101 |
| e is pepet ě, as are ê ĕ ə (ê in the Dutch-era spelling); é è are taling é | Sêrat, pêpêt, soré | sěrat, pěpět, soré | ꦱꦼꦫꦠ꧀, ꦥꦼꦥꦼꦠ꧀, ꦱꦺꦴꦫꦺ | |
| eu is pepet with tarung | reungeu | ṛöṅö | ꦉꦴꦔꦼꦴ | p. 67 |
| Cakra, keret, pengkal after a consonant | krasa, prelu, setya | kŕasa, pŕělu, sětỿa | ꦏꦿꦱ, ꦥꦽꦭꦸ, ꦱꦼꦠꦾ | p. 85 |
| re, le: pa cerek, nga lelet; pasangan la + pepet after a consonant in a word | resik, lenga, klebu | ṛsik, ḷṅa, klěbu | ꦉꦱꦶꦏ꧀, ꦊꦔ, ꦏ꧀ꦭꦼꦧꦸ | pp. 67, 86, 97 |
| Three tiers only over la, wa, cakra, keret, pengkal, or beside pasangan ha sa pa; else pangkon | mènèk klapa, nulis status | ménék klapa, nulis status | ꦩꦺꦤꦺꦏ꧀ꦏ꧀ꦭꦥ, ꦤꦸꦭꦶꦱ꧀ꦱ꧀ꦠꦠꦸꦱ꧀ | p. 126 |
| Rekan, by their Arabic letter | khutbah, syarat, shalat, zaman | ḫutbaḥ, šarat, s̤alat, zaman | ꦏ꦳ꦸꦠ꧀ꦧꦃ, ꦯ꦳ꦫꦠ꧀, ꦰ꦳ꦭꦠ꧀, ꦗ꦳ꦩꦤ꧀ | p. 68 |

An example of the third-tier rule: *pelabuhan Gdansk* gives *pělabuhan/ gdanṣk*, because the ga
of *Gdansk* would sit under the pasangan of *-han* with da under it.

Rekan come from kh gh dz zh ts sy sh ḥ z f v x q and ‘ain (ʿ, or ‘ ’ ' between letters):
ḫ ġ ḏ ẓ ṯ š s̤ h̤ z f v x q ʿ. The [JGST doc](jv-Java-t-jv-latn-m0-jgst.md#rekan) explains
the letters.

## What it cannot know

- **Swara.** KAJ writes the vowel-initial syllables of names and loanwords with aksara swara
  (*Abdul*, *impor*, *aurat*) and those of native words with ha. As in jv-Java-t-jv-latn, a
  vowel-initial word that is capitalized and comes after another word, a comma or a hyphen begins
  with swara, which is a bare vowel in JGST. Ai and Au there are the swara ai and au, ꜽ and ꜷ.
  Every other vowel starting a word gets ha. `ˆ` (U+02C6, or `^`) before a vowel asks for swara
  wherever it stands (*ˆAllah* → *allaḥ*, *maˆaf* → *maˆaf*); JGST keeps the `ˆ` only inside a
  word. See [jv-Java-t-jv-latn](jv-Java-t-jv-latn.md) for the choice of mark.
- **Roots and affixes.** KAJ states the assimilation rules for roots (*tembung lingga*) and
  prefixed words (pp. 125-129). Here they apply wherever the letters meet in a word. That is right
  across a prefix (KAJ p. 117: *dakslonjoraké* ꦢꦏ꧀ꦰ꧀ꦭꦺꦴꦚ꧀ꦗꦺꦴꦫꦏꦺ, kṣa) and does not matter
  for suffixes, which begin with a vowel, except *-ku* after s: *berasku* keeps sa (ꦧꦼꦫꦱ꧀ꦏꦸ).
  A root that happens to end in *-sku* would come out wrong; a dictionary would settle it.
- **Etymology.** Murda, dirgha (ā ī ū) and mahaprana letters that come from Sanskrit (*dharma*
  with ꦣ) are not marked in PUJL. For murda (KAJ pp. 4-5), a converter that knows the word can
  ask for it as in [jv-Java-t-jv-latn](jv-Java-t-jv-latn.md): `ʺ` (U+02BA) before a revered
  name writes every letter that has a murda with it (*ʺPaku ʺAlam* → *p̣aḳu alam*, *ʺGusti ʺHayu*
  → *g̣uśthi hayu*, as KAJ p. 5 has them), `ʹ` (U+02B9) before an ordinary person's name only the
  first in the word (*ʹBudi Harja* → *ḅudi haṙjja*). Murda ta is JGST *th* (ꦡ), murda nya *jñ*
  (ꦘ), ra *ṟ* (ꦬ, only starting a syllable). Neither are ض and ط, which PUJL writes dh and th (p. 68).

## Where KAJ disagrees with itself

KAJ's letter tables give each aksara a Latin name; its spelling rules and examples spell words.
Where the two disagree on what a PUJL letter means, this transform follows the words: PUJL is a
spelling of Javanese, and Javanese has no aspirated stops, so the tables can only borrow labels
for ꦑ ꦓ ꦣ ꦡ. This settles dh th (ꦝ ꦛ, not the ꦣ ꦡ of p. 131), sy sh (ꦯ꦳ ꦰ꦳, not the ꦯ ꦰ of
pp. v and 130) and kh gh, below.

- *kandha* is ꦏꦤ꧀ꦝ on p. 98, with na, beside *tandha* ꦠꦟ꧀ꦝ and *randha* ꦫꦟ꧀ꦝ in the same
  table. It is a misprint: the same word is ꦏꦟ꧀ꦝ on p. 92 and p. 104 (*kandha*,
  *kandhaa* ꦏꦟ꧀ꦝꦲ), as rule k (p. 128) requires. This transform writes ꦟ.
- *Airlangga* is ꦍꦂꦭꦁꦒ on p. 67, with cecak and no doubling, against the rules on p. 84: a misprint.
  This transform follows the rules: ꦍꦂꦭ꧀ꦭꦔ꧀ꦒ.
- **kh and gh.** The JGST table gives PUJL *kha* and *gha* to ꦑ and ꦓ (p. iii); the rekan tables
  give them to ꦏ꦳ and ꦒ꦳ (pp. 8, 68). This transform follows the rekan tables, which spell words
  (*khutbah*, *ghafur*), where p. iii only labels letters. Settled, on the principle above.
- **ch and jh** have only the table (p. iii): ꦖ and ꦙ, JGST *c̣* and *j̣*. No KAJ word spells
  them, so the principle gives no answer and this transform follows the table: *Chandra* gives
  *c̣andŕa* ꦖꦤ꧀ꦢꦿ. In real text, ch is mostly the pre-1972 spelling of kh and ḥ (*Muchtar*,
  *Achmad*), which a dictionary has to settle.
- The JGST letters themselves: see
  [jv-Java-t-jv-latn-m0-jgst](jv-Java-t-jv-latn-m0-jgst.md#where-kaj-disagrees-with-itself).

## Not the same as the Simplified transform

- The layar rule (p. 84) applies to every word, loans and names included: *kertas* →
  *kěṙttas* ꦏꦼꦂꦠ꧀ꦠꦱ꧀. Simplified writes ꦏꦼꦂꦠꦱ꧀.
- Two a's take panglancar ha (*lungaa* ꦭꦸꦔꦲ, p. 127). Simplified writes swara a (*maaf* ꦩꦄꦥ꦳꧀).
- An o before a vowel takes ha (*hoaks*, p. 127). Simplified writes wa.
- A nasal or s before a pasangan of another class, and ks in a word: see the table above.
  Simplified keeps na and sa there (*kanca* ꦏꦤ꧀ꦕ, *paksa* ꦥꦏ꧀ꦱ).
- Medial h and ng take a pasangan, where Simplified writes wignyan and cecak (*mahkota*
  ꦩꦃꦏꦺꦴꦠ, *bangkit* ꦧꦁꦏꦶꦠ꧀).
- A consonant before a vowel-initial suffix (-an, -i, -a, -ana, -ake…) is not doubled
  (*tinulisan* ꦠꦶꦤꦸꦭꦶꦱꦤ꧀, pp. 107-108, rule a on p. 124). Simplified doubles it
  (ꦠꦶꦤꦸꦭꦶꦱ꧀ꦱꦤ꧀, pp. 44-47), which jv-Java-t-jv-latn does not do either, for want of morphology.
  Neither orthography doubles a consonant inside a root or before an infix (pp. 51, 97).

## Output conventions

- JGST is written in lowercase, in NFC.
- Spaces, hyphens, digits and punctuation pass through. jv-Java-t-jv-latn-m0-jgst handles them.
- ḍ or ṭ before h gets a space, or JGST would read ḍh ṭh (ꦞ ꦜ): *madhhab* → *maḍ hab*.
- ‘ ’ ʼ and `'` between letters are ‘ain: *Jum'at* → *jumʿat*.
- Single quotation marks are written ‘ ’, which jv-Java-t-jv-latn-m0-jgst makes pada piseleh
  (KAJ p. 33): *'Aku mangan' jaré* → *‘haku maṅan’ jaré*. ‘ or `'` where a word starts opens a
  quotation when a closing ’ or `'` (one not before a letter) follows on the line; otherwise ‘
  before a letter is ‘ain: *‘idul* → *ʿidul* (KAJ p. 8).
- Abbreviations with a full stop are spelled as syllables, as in jv-Java-t-jv-latn, and a
  capital vowel as a bare vowel, which is swara (p. 63): *R.M.* → *ra,ma,*, *R.A.* → *ra,a,*.
