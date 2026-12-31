import unittest
from replay import ROOT, replay, read_tree, audit


class TraceTest(unittest.TestCase):
    def test_original_mixes_two_observations(self):
        for n in (1, 2):
            row = replay(ROOT / f'stock{n}')
            self.assertEqual(row['reported'], (row['refreshed'][0], row['saved'][1]))
            self.assertNotEqual(row['saved'][1], row['refreshed'][1])
            self.assertFalse(row['consistent'])

    def test_patched_names_searched_snapshot(self):
        for n in (1, 2):
            row = replay(ROOT / f'patched{n}')
            self.assertEqual(row['reported'], row['saved'])
            self.assertTrue(row['consistent'])

    def test_inconsistent_refresh_sequence(self):
        p = ROOT / 'patched1'
        self.assertFalse(audit((p/'saved.txt').read_text(), (p/'error.txt').read_text().replace('current seq: 2', 'current seq: 8'))['consistent'])

    def test_reject_filtered_or_missing_tree(self):
        for tree in ('', 'seq=1\n[e1] view', 'seq=1\n[e0] view\n[e2] text'):
            with self.assertRaises(ValueError):
                read_tree(tree)
