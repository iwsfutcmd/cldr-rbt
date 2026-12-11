"""Build the four aksara → Latin transforms from the rule parts in this folder.

    python tools/jv_reverse/build.py           # write common/transforms/*.xml
    python tools/jv_reverse/build.py --check   # exit 1 if the XML differs from what this builds

The rules are long, regular tables (one line per consonant or rekan), so they are generated:
the parts here hold the hand-written rules, and this script adds the tables and the
Traditional readings. Edit the parts or this script, not the XML, then rebuild and run
tools/test_transforms.py. The test data of these transforms are kept by hand.

    jv-Latn-t-jv-java-m0-jgst        aksara → JGST (jgst_head.txt, tables, jgst_tail.txt)
    jv-Latn-t-jv-java                aksara → PUJL (pujl_head.txt, tables, pujl_tail.txt)
    jv-Latn-t-jv-java-m0-jgst-trad   the JGST one, with word ends of Traditional spelling
    jv-Latn-t-jv-java-m0-trad        the PUJL one, likewise
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', '..', 'common', 'transforms')
D = '\u0323'  # combining dot below


def part(name):
    with open(os.path.join(HERE, name), encoding='utf-8') as f:
        return f.read()


def _u(m):
    return '\\u%04X' % ord(m.group(0))


INVISIBLE = '[\u200b-\u200f\u2060-\u2064\ufeff]'
COMBINING = '[\u0300-\u036f\u20d0-\u20ff]'


def escape(rules):
    """Invisible characters as \\u escapes everywhere, and combining marks in the rules
    themselves (not in comments), as in the other files."""
    out = []
    for line in rules.split('\n'):
        line = re.sub(INVISIBLE, _u, line)
        m = re.search(r'(^|\s)#', line)
        code, comment = (line[:m.start()], line[m.start():]) if m else (line, '')
        out.append(re.sub(COMBINING, _u, code) + comment)
    return '\n'.join(out)


# ----------------------------------------------------------------------------------------
# JGST

JGST_CONS = [('ꦏ', 'k'), ('ꦑ', 'ḳ'), ('ꦐ', 'q'), ('ꦒ', 'g'), ('ꦓ', 'g' + D), ('ꦔ', 'ṅ'), ('ꦕ', 'c'),
             ('ꦖ', 'c' + D), ('ꦗ', 'j'), ('ꦙ', 'j' + D), ('ꦘ', 'jñ'), ('ꦚ', 'ñ'), ('ꦛ', 'ṭ'), ('ꦜ', 'ṭh'),
             ('ꦝ', 'ḍ'), ('ꦞ', 'ḍh'), ('ꦟ', 'ṇ'), ('ꦠ', 't'), ('ꦡ', 'th'), ('ꦢ', 'd'), ('ꦣ', 'dh'), ('ꦤ', 'n'),
             ('ꦥ', 'p'), ('ꦦ', 'p' + D), ('ꦧ', 'b'), ('ꦨ', 'ḅ'), ('ꦩ', 'm'), ('ꦪ', 'y'), ('ꦫ', 'r'),
             ('ꦬ', 'ṟ'), ('ꦭ', 'l'), ('ꦮ', 'w'), ('ꦯ', 'ś'), ('ꦰ', 'ṣ'), ('ꦱ', 's'), ('ꦲ', 'h')]
JGST_REKAN = [('ꦏ', 'ḫ', 'خ'), ('ꦒ', 'ġ', 'غ'), ('ꦢ', 'ḏ', 'ذ'), ('ꦱ', 'ṯ', 'ث'), ('ꦯ', 'š', 'ش'),
              ('ꦣ', 'ẓ', 'ظ'), ('ꦗ', 'z', 'ز'), ('ꦔ', 'ʿ', 'ع'), ('ꦲ', 'h̤', 'ح'), ('ꦰ', 's̤', 'ص'),
              ('ꦝ', 'd̤', 'ض'), ('ꦡ', 't̤', 'ط'), ('ꦥ', 'f', 'ف'), ('ꦮ', 'v', ''), ('ꦑ', 'x', '')]


def jgst():
    L = [part('jgst_head.txt')]
    L.append('''######################################################################
# 1. Rekan: letters with cecak telu, by the Arabic letter they write
######################################################################
''')
    for a, l, ar in JGST_REKAN:
        L.append(f'{a}꦳ }} $after → {l} ;  {a}꦳ → {l}a ;' + (f'   # {ar}' if ar else ''))
    L.append('꦳ } $after → ⃛ ;         # any other letter with cecak telu: l⃛')
    L.append('꦳ → ⃛ a ;')
    L.append('''
######################################################################
# 2. Consonants, with the inherent a unless a sign follows
######################################################################
''')
    for a, l in JGST_CONS:
        L.append(f'{a} }} $kill → {l} ;  {a} → {l}a ;')
    L.append(part('jgst_tail.txt'))
    return '\n'.join(L)


# ----------------------------------------------------------------------------------------
# PUJL

PUJL_CONS = [('ꦏ', 'k'), ('ꦑ', 'k'), ('ꦐ', 'q'), ('ꦒ', 'g'), ('ꦓ', 'g'), ('ꦕ', 'c'), ('ꦖ', 'c'),
             ('ꦗ', 'j'), ('ꦙ', 'j'), ('ꦘ', 'ny'), ('ꦚ', 'ny'), ('ꦛ', 'th'), ('ꦜ', 'th'), ('ꦝ', 'dh'),
             ('ꦞ', 'dh'), ('ꦟ', 'n'), ('ꦠ', 't'), ('ꦡ', 't'), ('ꦢ', 'd'), ('ꦣ', 'dh'), ('ꦤ', 'n'), ('ꦥ', 'p'),
             ('ꦦ', 'p'), ('ꦧ', 'b'), ('ꦨ', 'b'), ('ꦩ', 'm'), ('ꦪ', 'y'), ('ꦫ', 'r'), ('ꦬ', 'r'), ('ꦭ', 'l'),
             ('ꦮ', 'w'), ('ꦯ', 's'), ('ꦰ', 's'), ('ꦱ', 's')]
PUJL_REKAN = [('ꦏ', 'kh'), ('ꦒ', 'gh'), ('ꦢ', 'dz'), ('ꦱ', 'ts'), ('ꦯ', 'sy'), ('ꦝ', 'zh'), ('ꦣ', 'zh'),
              ('ꦗ', 'z'), ('ꦔ', '‘'), ('ꦲ', 'ḥ'), ('ꦰ', 'sh'), ('ꦭ', 'dl'), ('ꦡ', 'th'), ('ꦥ', 'f'),
              ('ꦮ', 'v'), ('ꦑ', 'x')]
ABBREVIATIONS = [('ꦧ', 'B'), ('ꦕ', 'C'), ('ꦢ', 'D'), ('ꦒ', 'G'), ('ꦲ', 'H'), ('ꦗ', 'J'), ('ꦏ', 'K'),
                 ('ꦭ', 'L'), ('ꦩ', 'M'), ('ꦤ', 'N'), ('ꦥ', 'P'), ('ꦐ', 'Q'), ('ꦫ', 'R'), ('ꦱ', 'S'),
                 ('ꦠ', 'T'), ('ꦮ', 'W'), ('ꦪ', 'Y'), ('ꦄ', 'A'), ('ꦆ', 'I'), ('ꦈ', 'U'), ('ꦌ', 'E'),
                 ('ꦎ', 'O')]


# Taling is è in a syllable closed at the end of a root or a word (kabèh, senèn, dhèwèk):
# Robson & Wibisono write è in 99% of closed final syllables and é in 99% of open ones. The
# aksara run words together, so only where they show such an end is it è; elsewhere é.
TALING_HEAD = '''
######################################################################
# Taling closing a root or a word is è, where the aksara show the end:
# a doubled consonant (Simplified doubles the last consonant of a root
# before a suffix that starts with a vowel, KAJ pp. 44-47, and older
# books before a word that does), punctuation, a comma pangkon, the end
# of the text, or a word start (pa cerek, nga lelet, swara). Robson &
# Wibisono write è in 99% of closed final syllables. Elsewhere taling
# is é (the aksara do not say).
######################################################################

ꦺ } ꦁ ꦔ → è ;                          # nunggangnga (KAJ p. 44)
ꦺ } ꦂ ꦫ → è ;                          # sabarra
ꦺ } ꦃ ꦲ → è ;'''

TALING_TAIL = '''# A visible pangkon for a third tier is also written inside a word (énclok,
# gèmblok): é
ꦺ } $cons ꦳? ꧀ \\u200C [[ꦏ-ꦲ] - [ꦲ ꦱ ꦥ ꦰ]] ꦳? ꧀ \\u200C? [[ꦏ-ꦲ] - [ꦲ ꦱ ꦥ ꦰ ꦫ ꦪ]] → é ;
ꦺ } [ꦀ ꦁ ꦂ ꦃ] [^ꦀ-꧀] → è ;              # kabèh.
ꦺ } [ꦀ ꦁ ꦂ ꦃ] $ → è ;
ꦺ } $cons ꦳? ꧀ [^ꦀ-꧀] → è ;             # bèbèk, (and a comma pangkon)
ꦺ } $cons ꦳? ꧀ $ → è ;
ꦺ } $cons ꦳? ꧀ [ꦉ ꦊ ꦋ $vowelSwara] → è ;
'''


def pujl():
    L = [part('pujl_head.txt')]
    L.append('''######################################################################
# 1. Rekan (KAJ p. 8)
######################################################################

# A rekan after layar is doubled in Traditional writing like any letter
# but ha, nga and nya (KAJ p. 84; KAJ gives no example with a rekan):
# ꦥꦂꦥ꦳꧀ꦥ꦳ꦸꦩ꧀ → parfum''')
    for a, l in PUJL_REKAN:
        L.append(f'r {{ {a}꦳ ꧀ }} {a}꦳ → ;')
    L.append("ꦔ꦳ } ꧀ [^ꦀ-ꦲ] → ʿ ;            # ‘ain not before a letter: ʿ")
    for a, l in PUJL_REKAN:
        L.append(f'{a}꦳ }} $after → {l} ;  {a}꦳ → {l}a ;')
    L.append('꦳ → ;                          # cecak telu on any other letter')
    L.append('''
######################################################################
# 2. Consonants, with the inherent a unless a sign follows. Murda and
#    mahaprana are written as the plain letter.
######################################################################

# A letter and pada lingsa run on is an abbreviation (KAJ pp. 30, 63),
# a vowel written with swara; the last may take pada lungsi:
# ꦫ꧈ꦩ꧈ ꦱꦸꦭꦂꦠ → R.M. sularta, ꦥ꧈ꦏ꧈ꦱ꧉ → P.K.S.
''')
    for a, l in ABBREVIATIONS:
        L.append(f"$wordStart {{ {a} ꧈ }} $letter → {l} '.' ;  [A-Z] '.' {{ {a} [꧈ ꧉] → {l} '.' ;")
    L.append('''
# ha starting a word is not written: ꦲꦏꦸ → aku. Inside a word it is h.
$wordStart { ꦲ } [ꦴ-ꦼ] → ;
$wordStart { ꦲ → a ;
ꦲ } $kill → h ;  ꦲ → ha ;

# nga starting a word before la, wa, cakra, pengkal (KAJ p. 41) starts a
# word even where the aksara run on: ꦲꦶꦏꦶꦔ꧀ꦭꦸꦩ꧀ꦥꦸꦏ꧀ → iki nglumpuk
[[:L:][:M:]] { ꦔ } [ꦿ ꦾ] → ' ' ng ;
[[:L:][:M:]] { ꦔ } ꧀ [ꦭ ꦮ] → ' ' ng ;
ꦔ } $kill → ng ;  ꦔ → nga ;
''')
    L.append("""
# Traditional: nc nj are written with nya (KAJ p. 38), a consonant after
# layar is doubled (rangkep sigeg, p. 127), ya after layar takes pengkal
ꦚ } ꧀ [ꦕ ꦖ ꦗ ꦙ] → n ;""")
    for a, l in PUJL_CONS:
        L.append(f'r {{ {a} ꧀ }} {a} → ;')
    L.append('r { ꦪ } ꦾ → ;')
    L.append('')
    for a, l in PUJL_CONS:
        L.append(f'{a} }} $kill → {l} ;  {a} → {l}a ;')
    L.append(TALING_HEAD)
    for a, l in PUJL_CONS:
        L.append(f'ꦺ }} {a} ꧀ {a} → è ;')
    L.append(TALING_TAIL)
    L.append(part('pujl_tail.txt'))
    return '\n'.join(L)


# ----------------------------------------------------------------------------------------
# Traditional readings: the same rules, with word ends where Traditional spelling shows them

PLAIN = 'ꦏ ꦐ ꦒ ꦕ ꦗ ꦛ ꦝ ꦠ ꦢ ꦤ ꦥ ꦧ ꦩ ꦭ ꦮ ꦱ'  # doubled after layar in a word (not ha nga nya ra; ya apart)

VARS = f'''
# Traditional: wignyan and cecak only close a word (KAJ pp. 84-85), and
# inside a word the consonant after layar is doubled, or is ṣa, ṇa, or ya
# with pengkal (pp. 84, 97-98). So a letter after wignyan or cecak, and
# swara or a plain consonant with a vowel after layar, start a word.
# Layar before ha, nga, nya or ra, or before a consonant that closes the
# word (smart), may not. Nor is a word end read where KAJ shows none:
# before a rekan (KAJ has no example of one after layar), or before
# na or sa that closes a word.
$plain = [{PLAIN}] ;
'''

JGST_TRAD_HEAD = '''#
# Javanese: Traditional Javanese script → JGST Latin, with word spaces
# (jv-Java → jv-Latn/JGST, Traditional)
#
# As jv-Latn-t-jv-java-m0-jgst, for aksara in the Traditional spelling
# of Tata Tulis Aksara Jawa: Simplified dan Tradisional (Kongres Aksara
# Jawa I, Yogyakarta, 2021). There wignyan and cecak only close a word
# (pp. 84-85), and the consonant after layar in a word is doubled or
# changed (p. 84), so those signs show where words end, and the output
# has a space there: ꦏꦕꦁꦲꦶꦗꦺꦴ → kacaŋ hijo, ꦥꦱꦂꦏꦺꦴꦠ → pasaṙ kota.
# jv-Java-t-jv-latn-m0-jgst turns the output back into the same aksara,
# as it does that of jv-Latn-t-jv-java-m0-jgst: the two differ only in
# spaces. Simplified aksara write wignyan, cecak and layar inside words
# (ꦧꦁꦏꦶꦠ꧀ bangkit), so read them with jv-Latn-t-jv-java-m0-jgst.
#
# Otherwise as jv-Latn-t-jv-java-m0-jgst: ˆ before swara after a dead
# consonant (ꦥꦏ꧀ꦄꦭꦶ → pakˆali) and for ě ö after ṛ ḷ; a space between
# a dead consonant and a pasangan that would read as one letter
# (jagat hana); / for a visible pangkon.
#
'''

PUJL_TRAD_HEAD = '''#
# Javanese: Traditional Javanese script → Latin (jv-Java → jv-Latn,
# Traditional)
#
# As jv-Latn-t-jv-java, for aksara in the Traditional spelling of Tata
# Tulis Aksara Jawa: Simplified dan Tradisional (Kongres Aksara Jawa I,
# Yogyakarta, 2021). There wignyan and cecak only close a word (pp.
# 84-85), and the consonant after layar in a word is doubled or changed
# (p. 84), so those signs show where words end: the output has a space
# there, and a word that starts with ha after it loses the ha like any
# other (ꦏꦕꦁꦲꦶꦗꦺꦴ → kacang ijo, ꦥꦱꦂꦏꦺꦴꦠ → pasar kota). The Traditional
# chain, jv-Latn-t-jv-latn-m0-jgst then jv-Java-t-jv-latn-m0-jgst, turns
# the output back into the same aksara. Simplified aksara write wignyan,
# cecak and layar inside words (ꦧꦁꦏꦶꦠ꧀ bangkit), so read them with
# jv-Latn-t-jv-java.
#
# Otherwise as jv-Latn-t-jv-java: lossy (murda and mahaprana are the
# plain letter, dirga the plain vowel); ha starting a word is not
# written; swara after a word is a capitalized word, and elsewhere takes
# ˆ (U+02C6); a word starts at pa cerek, nga lelet, and
# where PUJL would read a dead consonant and a pasangan together;
# pangkon + ZWNJ is a comma, or a space where it stands for a third
# tier (KAJ p. 126: in Traditional writing that is across words). Taling
# is è before a word end that Traditional spelling shows, as below.
#
'''

CLASS = """# Traditional: in a word, ks is kṣa, n before ca ja ṭa ḍa is ña ṇa, and
# s before them śa ṣa (KAJ pp. 125-129), so the plain letters meet only
# across words (not before rekan: ts, z, kh). s before ka is ṣa too,
# but the suffix -ku keeps sa (berasku, p. 117).
ꦏ ꧀ } ꦱ [^꦳] → 'k ' ;
ꦤ ꧀ } [ꦕ ꦗ ꦛ ꦝ] [^꦳] → 'n ' ;
ꦱ ꧀ } [ꦕ ꦗ ꦛ ꦝ] [^꦳] → 's ' ;
ꦱ ꧀ } ꦏ [^ꦸ ꦳] → 's ' ;

"""

ENDS = '''ꦁ } [ꦄ-ꦲ] → 'NG ' ;C1
ꦃ } [ꦄ-ꦲ] → 'H ' ;
ꦂ } $plain [^꧀ ꦳] → 'R ' ;
ꦂ } [$plain - [ꦭ ꦮ]] ꧀ [ꦭ ꦮ] → 'R ' ;     # a cluster after layar is doubled too: pasar Klewer
ꦂ } [ꦤ ꦱ] ꧀ [ꦏ-ꦱ] → 'R ' ;          # in a word a cluster after layar starts with ṇa or ṣa
ꦂ } ꦪ [^꧀ ꦾ ꦿ] → 'R ' ;
ꦂ } [$vowelSwara ꦊ ꦋ] → 'R ' ;
'''


def ends(ng, h, r, c1=''):
    return ENDS.replace('NG', ng).replace("'H '", f"'{h} '").replace("'R '", f"'{r} '").replace('C1', c1)


def taling_trad():
    """Taling before a word end that Traditional spelling shows (ENDS) is è: ꦏꦧꦺꦃꦲꦏꦸ →
    kabèh aku."""
    out = ['# Traditional: taling before wignyan or cecak, or before layar where a word',
           '# ends (above), closes a word: è']
    for line in ENDS.replace('C1', '').splitlines():
        sign, rest = line.split(' } ', 1)
        context = rest.split(' → ')[0]
        out.append(f'ꦺ }} {sign} {context} → è ;')
    return '\n'.join(out) + '\n'


def replace_head(text, new):
    return new + '\n' + text[text.index(':: ['):]


def insert(text, anchor, block):
    assert text.count(anchor) == 1, anchor
    return text.replace(anchor, block + anchor)


def sub(text, old, new):
    assert text.count(old) == 1, old
    return text.replace(old, new)


def after_vars(text):
    i = text.index('$letter = [ꦀ-ꦲ] ;')
    j = text.index('\n\n', i)
    return text[:j] + '\n' + VARS.rstrip('\n') + text[j:]


def jgst_trad(j):
    j = replace_head(j, JGST_TRAD_HEAD)
    j = after_vars(j)
    j = insert(j, 'ꦀ → ṃ ;', ends('ŋ', 'ḥ', 'ṙ', '              # word ends (Traditional)'))
    return insert(j, 'ꦏ } $kill → k ;  ꦏ → ka ;', CLASS)


def pujl_trad(p):
    p = replace_head(p, PUJL_TRAD_HEAD)
    p = after_vars(p)
    p = sub(p, "# Ha after wignyan may start a word (rawuh ana), or be the root's h\n# written twice before a suffix, as Simplified writes it (KAJ pp. 44-50:\n# omahé ꦲꦺꦴꦩꦃꦲꦺ, lenggahan ꦊꦁꦒꦃꦲꦤ꧀): it is left alone, as after cecak\n# and layar (panghasilan, dirham).\n",
            '# Word ends (Traditional): kacang ijo, gajah mati, pasar kota\n'
            + ends('ng', 'h', 'r'))
    p = insert(p, 'ꦏ } $kill → k ;  ꦏ → ka ;', CLASS)
    p = insert(p, '# A visible pangkon for a third tier is also written inside a word', taling_trad())
    p = sub(p, '# A visible pangkon for a third tier is also written inside a word (énclok,\n# gèmblok): é\n',
            '# A visible pangkon for a third tier is a word end in Traditional writing\n# (KAJ p. 126): è\n')
    p = sub(p, 'ꦰ ꦫ ꦪ]] → é ;', 'ꦰ ꦫ ꦪ]] → è ;')
    p = sub(p, '''# nga starting a word before la, wa, cakra, pengkal (KAJ p. 41) starts a
# word even where the aksara run on: ꦲꦶꦏꦶꦔ꧀ꦭꦸꦩ꧀ꦥꦸꦏ꧀ → iki nglumpuk
[[:L:][:M:]] { ꦔ } [ꦿ ꦾ] → ' ' ng ;
[[:L:][:M:]] { ꦔ } ꧀ [ꦭ ꦮ] → ' ' ng ;
''', '''# nga before la, wa, cakra, pengkal: Traditional writes it so inside a
# word too (panglima ꦥꦔ꧀ꦭꦶꦩ), so it is no word start here: ꦲꦶꦏꦶꦔ꧀ꦭꦸꦩ꧀ꦥꦸꦏ꧀
# → ikinglumpuk, not iki nglumpuk
''')
    p = sub(p, '[a A] { ꦄ } [^ꦼ ꦴ] → a ;\n[e é E É] { ꦈ } [^ꦴ] → u ;\n', '')
    p = sub(p, "# Two vowels in a word (KAJ pp. 58-62): maaf → ꦩꦄꦥ꦳꧀, néutron → ꦤꦺꦈꦠꦿꦺꦴꦤ꧀\n",
            "# Two vowels in a word: Traditional writes ha or a glide (KAJ pp. 127-128),\n# so swara there is a word start or takes ˆ.\n")
    p = sub(p, 'ꦉ ꦴ? → re ;                    # pa cerek\n[ꦊ ꦋ] → le ;                   # nga lelet\n',
            'ꦉ ꦴ → reu ;                     # pa cerek with tarung: reungeu (KAJ p. 67)\nꦉ → re ;                        # pa cerek\n'
            'ꦋ → leu ;                       # nga lelet with tarung\nꦊ → le ;                        # nga lelet\n')
    p = sub(p, '꧀ \\u200C } $third → ;   # a visible pangkon instead of a third tier',
            "꧀ \\u200C } $third → ' ' ;   # a visible pangkon instead of a third tier: in\n"
            '                                  # Traditional writing only across words (gad mgi)')
    return p


# ----------------------------------------------------------------------------------------

WRAP = '''<?xml version="1.0" encoding="UTF-8" ?>
<!DOCTYPE supplementalData SYSTEM "../../common/dtd/ldmlSupplemental.dtd">
<!--
Copyright © 1991-2026 Unicode, Inc.
CLDR data files are interpreted according to the LDML specification (http://unicode.org/reports/tr35/)
For terms of use, see http://www.unicode.org/copyright.html
-->
<supplementalData>
	<version number="$Revision$"/>
	<transforms>
		<transform source="jv_Java" target="jv_Latn"{variant} direction="forward" draft="contributed" alias="{alias}">
		<!-- The transform described in prose:
{prose}
		-->
			<tRule><![CDATA[
{rules}
			]]></tRule>
		</transform>
	</transforms>
</supplementalData>
'''

PROSE = {
    'jv-Latn-t-jv-java-m0-jgst': ('JGST', '''
Javanese script (aksara Jawa) to the Javanese General System of
Transliteration (JGST), the letter-for-letter Latin of Tata Tulis Aksara
Jawa (Kongres Aksara Jawa I, Yogyakarta, 2021). The inverse of
jv-Java-t-jv-latn-m0-jgst.'''),
    'jv-Latn-t-jv-java': (None, '''
Javanese script (aksara Jawa) to Javanese in everyday Latin (PUJL), as
Tata Tulis Aksara Jawa (Kongres Aksara Jawa I, Yogyakarta, 2021) pairs
them. Reads Simplified and Traditional aksara; what PUJL does not write
(murda, mahaprana, dirga) is lost.'''),
    'jv-Latn-t-jv-java-m0-jgst-trad': ('JGST_Traditional', '''
Javanese script (aksara Jawa) in the Traditional spelling of Tata Tulis
Aksara Jawa (Kongres Aksara Jawa I, Yogyakarta, 2021) to JGST, with a
space where that spelling shows a word ends: after wignyan and cecak,
after layar before a consonant that is not doubled, and between letters
that a word would assimilate (k sa, n or s before ca ja ṭa ḍa). As
jv-Latn-t-jv-java-m0-jgst otherwise; jv-Java-t-jv-latn-m0-jgst turns the
output back into the same aksara.'''),
    'jv-Latn-t-jv-java-m0-trad': ('Traditional', '''
Javanese script (aksara Jawa) in the Traditional spelling of Tata Tulis
Aksara Jawa (Kongres Aksara Jawa I, Yogyakarta, 2021) to everyday Latin
(PUJL), with a space where that spelling shows a word ends: after
wignyan and cecak, after layar before a consonant that is not doubled,
and between letters that a word would assimilate (k sa, n or s before ca
ja ṭa ḍa). As jv-Latn-t-jv-java otherwise. The Traditional chain,
jv-Latn-t-jv-latn-m0-jgst then jv-Java-t-jv-latn-m0-jgst, turns the
output back into the same aksara, except for murda and mahaprana.'''),
}


def wrap(alias, rules):
    variant, prose = PROSE[alias]
    prose = '\n'.join('\t\t  ' + l for l in prose.strip().splitlines())
    return WRAP.format(alias=alias, variant=f' variant="{variant}"' if variant else '', prose=prose,
                       rules=escape(rules).strip('\n'))


def build():
    j, p = jgst(), pujl()
    return {
        'jv-Latn-t-jv-java-m0-jgst': wrap('jv-Latn-t-jv-java-m0-jgst', j),
        'jv-Latn-t-jv-java': wrap('jv-Latn-t-jv-java', p),
        'jv-Latn-t-jv-java-m0-jgst-trad': wrap('jv-Latn-t-jv-java-m0-jgst-trad', jgst_trad(j)),
        'jv-Latn-t-jv-java-m0-trad': wrap('jv-Latn-t-jv-java-m0-trad', pujl_trad(p)),
    }


def main():
    check = '--check' in sys.argv[1:]
    stale = []
    for name, text in build().items():
        path = os.path.join(OUT, name + '.xml')
        if check:
            with open(path, encoding='utf-8') as f:
                if f.read() != text:
                    stale.append(name)
        else:
            with open(path, 'w', encoding='utf-8') as f:
                f.write(text)
            print('wrote', os.path.relpath(path))
    if stale:
        print('out of date (run tools/jv_reverse/build.py):', ', '.join(stale))
        sys.exit(1)


if __name__ == '__main__':
    main()
