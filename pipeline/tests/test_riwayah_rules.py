"""The rules and points give back every riwāyah, and every verse they and the rulings cite exists."""
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'pipeline/tools'))
import riwayah_rules as tool  # noqa: E402

RULES = tool.Rules()
POINTS = json.loads((tool.HERE / 'points.json').read_text())['points']
TEXTS = {r: tool.load(r) for r in RULES.riwayahs}
VERSES = {k: {v['n'] for v in json.loads((ROOT / f'sources/mutun/{k}.json').read_text())['verses']}
          for k in ('shatibiyyah', 'durrah')}
LINKS = json.loads((tool.HERE / 'point-verses.json').read_text())
THE_THREE = {r for q in ('abu-jafar', 'yaqub', 'khalaf-al-ashir') for r in RULES.qiraahs[q]}


class RiwayahRules(unittest.TestCase):
    def test_there_are_twenty(self):
        assert len(set(RULES.riwayahs)) == 20

    def test_every_riwayah_is_rebuilt(self):
        for riwayah in RULES.riwayahs:
            got = tool.rebuild(RULES, POINTS, riwayah, TEXTS['hafs'])
            got, text = {n: tool.written(w) for n, (w, _) in got.items()}, {n: tool.written(w) for n, w in TEXTS[riwayah].items()}
            wrong = [n for n in got.keys() | text.keys() if got.get(n) != text.get(n)]
            assert not wrong, (riwayah, len(wrong), sorted(wrong)[:5])

    def test_the_stored_order_of_marks_comes_back(self):
        name = lambda r: r + ('-islamweb' if r in tool.ISLAMWEB else '')
        for r in RULES.riwayahs:
            for word in json.loads((ROOT / f'data/mushaf/{name(r)}.json').read_text())['words']:
                assert tool.written(tool.canon(word)) == word

    def test_points_are_current(self):
        assert tool.build(RULES, TEXTS) == POINTS

    def test_every_rule_works_and_names_a_verse(self):
        ids = [r['id'] for r in RULES.document['rules']]
        assert len(ids) == len(set(ids))
        used = {i for r in RULES.riwayahs for n in TEXTS['hafs'] for i in RULES.apply(r, n, TEXTS['hafs'])[1]}
        assert not set(ids) - used
        for rule in RULES.document['rules']:
            assert rule['verses'] and all(v['n'] in VERSES[v['matn']] for v in rule['verses']), rule['id']
            for field in ('exceptions', 'khilaf'):
                for x in rule.get(field, []):
                    assert set(x) == {'verses', 'note'} | ({'readers'} if field == 'khilaf' else set()), rule['id']
                    assert x['note'] and x['verses'] and all(v['n'] in VERSES[v['matn']] for v in x['verses']), rule['id']
                    assert field == 'exceptions' or RULES.expand(x['readers']) <= set(RULES.riwayahs), rule['id']

    def test_every_ruling_has_a_verse_or_says_it_has_none(self):
        links = json.loads((ROOT / 'sources/scan-audit/matn-links.json').read_text())
        cases = [c['id'] for c in json.loads((ROOT / 'sources/scan-audit/open-cases.json').read_text())['cases']]
        assert [x['id'] for x in links['links']] == cases
        for x in links['links']:
            assert x['relation'] in links['relations']
            assert bool(x['verses']) == (x['relation'] != 'no_verse'), x['id']
            assert all(v['n'] in VERSES[v['matn']] for v in x['verses']), x['id']

    def test_every_reading_of_a_point_is_linked_or_says_why_not(self):
        assert [p['number'] for p in LINKS['points']] == [p['numbers'][0] for p in POINTS]
        for point, linked in zip(POINTS, LINKS['points']):
            read = {r for x in point['read'] for r in RULES.expand(x['by'])}
            for n in point['numbers']:
                assert {r for x in linked['links'] if n in x.get('numbers', [n])
                        for r in RULES.expand(x['by'])} == read, (linked['number'], n)
            for link in linked['links']:
                assert link['relation'] in LINKS['relations']
                assert set(link.get('numbers', [])) < set(point['numbers']), linked['number']
                for v in link.get('verses', []) + link.get('rule_verses', []):
                    assert v['n'] in VERSES[v['matn']], linked['number']

    def test_a_link_has_the_fields_of_its_relation(self):
        for linked in LINKS['points']:
            for link in linked['links']:
                relation = link['relation']
                if relation == 'text_check':
                    assert link['note'], linked['number']
                else:
                    assert 'note' not in link or (relation == 'states' and link['note']), linked['number']
                    assert bool(link.get('verses')) == (relation != 'writing'), linked['number']
                if 'rule_verses' in link:
                    assert relation == 'exception' and link['rule_verses'], linked['number']
                    assert link['rule_verses'] != link['verses'], linked['number']

    def test_the_verse_of_the_large_idgham_is_explained_once(self):
        verse = {'matn': 'shatibiyyah', 'n': 116}  # it names Abu Amr, but only al-Susi reads so
        assert [(RULES.expand(x['by']), x['verses']) for x in LINKS['known_from_practice'] if x['note']] == [
            ({'susi'}, [verse])]
        for linked in LINKS['points']:
            for link in linked['links']:
                if verse in link.get('verses', []) + link.get('rule_verses', []):
                    assert RULES.expand(link['by']) == {'susi'}, linked['number']

    def test_a_reader_is_linked_to_the_poem_of_his_qiraah(self):
        for linked in LINKS['points']:
            for link in linked['links']:
                readers, poems = RULES.expand(link['by']), {v['matn'] for v in link.get('verses', [])}
                if link['relation'] == 'states':
                    assert poems == {'durrah'} if readers <= THE_THREE else poems == {'shatibiyyah'}, linked['number']
                    assert readers <= THE_THREE or not readers & THE_THREE, linked['number']
                if link['relation'] == 'follows_asl':
                    assert readers <= THE_THREE and poems == {'shatibiyyah'}, linked['number']

    def test_a_rule_names_a_verse_of_each_poem_it_needs(self):
        for rule in RULES.document['rules']:
            readers, poems = RULES.expand(rule['readers']), {v['matn'] for v in rule['verses']}
            assert ('durrah' in poems) == bool(readers & THE_THREE), rule['id']
            assert ('shatibiyyah' in poems) or readers <= THE_THREE, rule['id']


if __name__ == '__main__':
    unittest.main()
