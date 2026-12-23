"""The rules and points give back every riwāyah, and every verse they and the rulings cite exists."""
import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'pipeline/tools'))
import riwayah_rules as tool  # noqa: E402

RULES = tool.Rules()
POINTS = json.loads((tool.HERE / 'points.json').read_text())['points']
TEXTS = {r: tool.load(r) for r in RULES.riwayahs}
VERSES = {k: {v['n'] for v in json.loads((ROOT / f'sources/mutun/{k}.json').read_text())['verses']}
          for k in ('shatibiyyah', 'durrah')}


def test_there_are_twenty():
    assert len(set(RULES.riwayahs)) == 20


@pytest.mark.parametrize('riwayah', RULES.riwayahs)
def test_a_riwayah_is_rebuilt(riwayah):
    got = tool.rebuild(RULES, POINTS, riwayah, TEXTS['hafs'])
    assert {n: tool.written(w) for n, (w, _) in got.items()} == \
        {n: tool.written(w) for n, w in TEXTS[riwayah].items()}


def test_the_stored_order_of_marks_comes_back():
    name = lambda r: r + ('-islamweb' if r in tool.ISLAMWEB else '')
    for r in RULES.riwayahs:
        for word in json.loads((ROOT / f'data/mushaf/{name(r)}.json').read_text())['words']:
            assert tool.written(tool.canon(word)) == word


def test_points_are_current():
    assert tool.build(RULES, TEXTS) == POINTS


def test_every_rule_works_and_names_a_verse():
    ids = [r['id'] for r in RULES.document['rules']]
    assert len(ids) == len(set(ids))
    used = {i for r in RULES.riwayahs for n in TEXTS['hafs'] for i in RULES.apply(r, n, TEXTS['hafs'])[1]}
    assert not set(ids) - used
    for rule in RULES.document['rules']:
        assert rule['verses'] and all(v['n'] in VERSES[v['matn']] for v in rule['verses']), rule['id']


def test_every_ruling_has_a_verse_or_says_it_has_none():
    links = json.loads((ROOT / 'sources/scan-audit/matn-links.json').read_text())
    cases = [c['id'] for c in json.loads((ROOT / 'sources/scan-audit/open-cases.json').read_text())['cases']]
    assert [x['id'] for x in links['links']] == cases
    for x in links['links']:
        assert x['relation'] in links['relations']
        assert bool(x['verses']) == (x['relation'] != 'no_verse'), x['id']
        assert all(v['n'] in VERSES[v['matn']] for v in x['verses']), x['id']
