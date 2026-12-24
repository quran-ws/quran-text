"""Each riwāyah as Ḥafṣ plus the rules and the points where it differs.

  rules.json   written by hand: a rule, its readers, its pattern, and the verses
               of the Shāṭibiyyah and the Durrah that state it
  points.json  written by this tool: every word the rules leave, with who reads it how

Ḥafṣ is the reference and is not mentioned. A point wins over the rules.

    python3 pipeline/tools/riwayah_rules.py build            write points.json
    python3 pipeline/tools/riwayah_rules.py check            rebuild every riwāyah and compare
    python3 pipeline/tools/riwayah_rules.py show ruways 1    print a surah in a riwāyah
    python3 pipeline/tools/riwayah_rules.py why warsh 2 4    say which rule or point changed each word
"""
import collections
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = ROOT / 'sources/riwayah-rules'
# One notation for all: the decoded islamweb texts, not the KFGQPC releases.
ISLAMWEB = {'hafs', 'shubah', 'bazzi', 'qalun', 'warsh', 'duri', 'susi'}
SHADDAH = '\u0651'
MARKS = '\u064b-\u0650\u0652-\u065f\u0670\u06d6-\u06ed\u08f0-\u08f2'
VOWELS = '[\u064b-\u0650]'


def canon(word):
    """The shaddah straight after its letter, so that a pattern can name the vowel."""
    return re.sub(f'([{MARKS}]+){SHADDAH}', lambda m: SHADDAH + m[1], word)


def written(word):
    """canon() undone: the order the texts are stored in."""
    return re.sub(f'{SHADDAH}([\u064b-\u0650\u08f0-\u08f2])', lambda m: m[1] + SHADDAH, word)


def load(riwayah):
    """Word number -> word, for one riwāyah."""
    name = riwayah + ('-islamweb' if riwayah in ISLAMWEB else '')
    mushaf = json.loads((ROOT / f'data/mushaf/{name}.json').read_text())
    missing = set(mushaf['numbering']['missing'])
    joined = {x['position']: x['numbers'] for x in mushaf['numbering']['written_joined']}
    words, n = {}, 1
    for position, word in enumerate(mushaf['words']):
        while n in missing:
            n += 1
        first, last = joined.get(position, [n, n])
        for number in range(first, last + 1):
            words[number] = canon(word)
        n = last + 1
    return words


def first_letter(word):
    return word[:1]


class Rules:
    def __init__(self, document=None):
        self.document = document or json.loads((HERE / 'rules.json').read_text())
        self.qiraahs = self.document['qiraahs']
        self.riwayahs = [r for pair in self.qiraahs.values() for r in pair]
        self.rules = [(rule, self.expand(rule['readers']), re.compile(rule['find']),
                       *(re.compile(rule[k]) if k in rule else None
                         for k in ('previous_word', 'next_word', 'not_in')))
                      for rule in self.document['rules']]

    def expand(self, readers):
        return {r for name in readers for r in self.qiraahs.get(name, [name])}

    def apply(self, riwayah, n, hafs):
        """The word as the rules give it, and the rules that changed it."""
        plain = word = hafs[n]
        previous, following = hafs.get(n - 1, ''), hafs.get(n + 1, '')
        used = []
        for rule, readers, find, before, after, not_in in self.rules:
            if riwayah not in readers or (before and not before.search(previous)) \
                    or (after and not after.search(following)) or (not_in and not_in.search(plain)):
                continue
            same = rule.get('same_letter')
            if same == 'next_word' and re.sub(f'[{MARKS}{SHADDAH}]', '', plain)[-1:] != first_letter(following):
                continue
            if same == 'previous_word' and re.sub(f'[{MARKS}{SHADDAH}]', '', previous)[-1:] != first_letter(plain):
                continue
            changed = find.sub(lambda m: re.sub(r'\\(\d)', lambda g: m.group(int(g[1])) or '',
                                                rule['replace']), word)
            if changed != word:
                used.append(rule['id'])
                word = changed
        return word, used

    def short(self, riwayahs):
        """The qirāʾah's name where both of its rāwīs agree."""
        out, rest = [], set(riwayahs)
        for name, pair in self.qiraahs.items():
            if rest >= set(pair):
                out.append(name)
            else:
                out += [r for r in pair if r in rest]
        return out


def build(rules, texts):
    """The words the rules leave, grouped where the same word is read the same way."""
    hafs, groups = texts['hafs'], collections.OrderedDict()
    for n in sorted(set().union(*texts.values())):
        read = collections.defaultdict(list)
        for riwayah in rules.riwayahs:
            target = texts[riwayah].get(n)
            if (rules.apply(riwayah, n, hafs)[0] if n in hafs else None) != target:
                read[target].append(riwayah)
        if read:
            key = (hafs.get(n), tuple(sorted((w or '', tuple(rules.short(v))) for w, v in read.items())))
            groups.setdefault(key, []).append(n)
    return [{'word': word and written(word), 'numbers': numbers,
             'read': [{'as': written(form) or None, 'by': list(by)} for form, by in read]}
            for (word, read), numbers in groups.items()]


def by_word(rules, points):
    out = {}
    for point in points:
        for read in point['read']:
            for riwayah in rules.expand(read['by']):
                for n in point['numbers']:
                    out[riwayah, n] = read['as'] and canon(read['as'])
    return out


def rebuild(rules, points, riwayah, hafs):
    """Word number -> (word, what changed it), from Ḥafṣ, the rules and the points alone."""
    fixed = by_word(rules, points) if isinstance(points, list) else points
    out = {}
    for n in sorted(set(hafs) | {k for r, k in fixed if r == riwayah}):
        if (riwayah, n) in fixed:
            word, used = fixed[riwayah, n], ['point']
        else:
            word, used = rules.apply(riwayah, n, hafs)
        if word is not None:
            out[n] = (word, used)
    return out


def cite(verses):
    return '، '.join(f"{v['matn']} {v['n']}" for v in verses)


def point_verses(rules, points):
    """(riwayah, word number) -> the links of its point that are for this word."""
    linked = {p['number']: p['links'] for p in json.loads((HERE / 'point-verses.json').read_text())['points']}
    out = collections.defaultdict(list)
    for point in points:
        for link in linked[point['numbers'][0]]:
            for riwayah in rules.expand(link['by']):
                for n in link.get('numbers', point['numbers']):
                    out[riwayah, n].append(link)
    return out


def places():
    """Word number -> (surah, ayah) as Ḥafṣ counts."""
    index = json.loads((ROOT / 'data/word-index.json').read_text())
    return {w['number']: (w['hafs']['surah'], w['hafs']['ayah']) for w in index['words'] if w.get('hafs')}


def check(rules, points, texts):
    hafs, fixed, wrong = texts['hafs'], by_word(rules, points), 0
    total = by_rule = 0
    for riwayah in rules.riwayahs:
        got = {n: w for n, (w, _) in rebuild(rules, fixed, riwayah, hafs).items()}
        want = texts[riwayah]
        differ = {n for n in set(hafs) | set(want) if hafs.get(n) != want.get(n)}
        ruled = {n for n in differ if (riwayah, n) not in fixed}
        bad = [n for n in set(got) | set(want) if got.get(n) != want.get(n)]
        total, by_rule, wrong = total + len(differ), by_rule + len(ruled), wrong + len(bad)
        print(f'{riwayah:14} {len(want):6} words  {len(differ):6} differ from Ḥafṣ  '
              f'{len(ruled):6} by rule  {len(differ) - len(ruled):5} by point  {len(bad)} wrong')
    print(f'{total} differences: {by_rule} by {len(rules.rules)} rules ({by_rule / total:.1%}), '
          f'the rest by {len(points)} points; {wrong} wrong')
    return wrong


def main(argv):
    command = argv[0] if argv else 'check'
    rules = Rules()
    if command in ('build', 'check'):
        texts = {r: load(r) for r in rules.riwayahs}
    if command == 'build':
        points = build(rules, texts)
        lines = ',\n'.join('  ' + json.dumps(p, ensure_ascii=False) for p in points)
        head = {'format': 'quran-riwayah-points', 'format_version': '1.0', 'reference_riwayah': 'hafs',
                'about': 'Every word that rules.json does not give. `numbers` are word-index numbers; '
                         '`as` null means the word is not in that riwayah, `word` null that it is not in Hafs.'}
        (HERE / 'points.json').write_text(json.dumps(head, ensure_ascii=False, indent=1)[:-2]
                                          + ',\n "points": [\n' + lines + '\n ]\n}\n')
    points = json.loads((HERE / 'points.json').read_text())['points']
    if command in ('build', 'check'):
        return 1 if check(rules, points, texts) else 0
    riwayah, surah, ayah = argv[1], int(argv[2]), int(argv[3]) if len(argv) > 3 else None
    hafs, where = load('hafs'), places()
    text = rebuild(rules, points, riwayah, hafs)
    ayahs = collections.OrderedDict()
    for n, (word, used) in text.items():
        if where.get(n, (0, 0))[0] == surah and ayah in (None, where[n][1]):
            ayahs.setdefault(where[n][1], []).append((n, written(word), used))
    names = {r['id']: r for r in rules.document['rules']}
    linked = point_verses(rules, points) if command == 'why' else {}
    for number, words in ayahs.items():
        print(number, ' '.join(w for _, w, _ in words))
        for n, w, used in words if command == 'why' else ():
            for u in used:
                rule = names.get(u)
                print('   ', written(hafs[n]) if n in hafs else '-', '→', w, ':',
                      f"{rule['name_ar']} ({cite(rule['verses'])})" if rule else 'point: ' + '; '.join(
                          ' '.join(filter(None, (link['relation'], cite(link.get('verses', [])), link.get('note'))))
                          for link in linked[riwayah, n]))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
