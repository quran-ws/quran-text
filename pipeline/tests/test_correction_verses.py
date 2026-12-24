"""Every correction of the islamweb texts has one verse link, and the link agrees with its relation."""
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'pipeline/tools'))
import riwayah_rules as tool  # noqa: E402

RULES = tool.Rules()
THE_THREE = {r for q in ('abu-jafar', 'yaqub', 'khalaf-al-ashir') for r in RULES.qiraahs[q]}
VERSES = {k: {v['n'] for v in json.loads((ROOT / f'sources/mutun/{k}.json').read_text())['verses']}
          for k in ('shatibiyyah', 'durrah')}
CORRECTIONS = json.loads((ROOT / 'sources/islamweb/corrections.json').read_text())['riwayahs']
DOCUMENT = json.loads((ROOT / 'sources/islamweb/correction-verses.json').read_text())
LINKS = DOCUMENT['links']


class CorrectionVerses(unittest.TestCase):
    def test_one_link_for_each_correction_in_the_same_order(self):
        assert [(x['riwayah'], x['number']) for x in LINKS] == [
            (riwayah, c['number']) for riwayah, corrections in CORRECTIONS.items() for c in corrections]

    def test_the_fields_and_the_verses_exist(self):
        for x in LINKS:
            where = x['riwayah'], x['number']
            assert set(x) - {'note'} == {'riwayah', 'number', 'relation', 'verses'}, where
            assert x['relation'] in DOCUMENT['relations'], where
            assert x.get('note', 'none given'), where
            cited = [(v['matn'], v['n']) for v in x['verses']]
            assert len(cited) == len(set(cited)), where
            assert all(n in VERSES[matn] for matn, n in cited), where

    def test_the_verse_of_the_large_idgham_is_explained_once(self):
        verse = {'matn': 'shatibiyyah', 'n': 116}  # it names Abu Amr, but only al-Susi reads so
        assert [(x['by'], x['verses']) for x in DOCUMENT['known_from_practice'] if x['note']] == [(['susi'], [verse])]
        assert {x['riwayah'] for x in LINKS if verse in x['verses']} == {'susi-islamweb'}

    def test_the_relation_and_the_verses_agree(self):
        for x in LINKS:
            where = x['riwayah'], x['number'], x['relation']
            poems = {v['matn'] for v in x['verses']}
            of_the_three = x['riwayah'].removesuffix('-islamweb') in THE_THREE
            if x['relation'] in ('slip', 'writing'):
                assert not poems, where
            elif x['relation'] == 'follows_asl':
                assert of_the_three and poems == {'shatibiyyah'}, where
            else:
                assert poems == ({'durrah'} if of_the_three else {'shatibiyyah'}), where


if __name__ == '__main__':
    unittest.main()
