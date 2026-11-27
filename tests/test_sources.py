"""检查离线资料的格式、引用和业务时点。"""
from pathlib import Path
import unittest

from inspect_inputs import read_table


DATA = Path(__file__).resolve().parents[1] / "data"
FIELDS = {
    'channels': ['path', 'source', 'target', 'native', 'closed_at', 'src_depth', 'dst_depth'],
    'opening_balances': ['chain', 'owner', 'asset', 'path', 'units'],
    'blocks': ['arrival', 'chain', 'height', 'hash', 'parent', 'head'],
    'packets': ['path', 'direction', 'sequence', 'block', 'at', 'sender', 'receiver', 'units', 'timeout_height'],
    'relay_reports': ['report', 'known', 'path', 'direction', 'sequence', 'chain', 'block', 'outcome'],
}


class InputBundleTest(unittest.TestCase):
    def test_csv_contract(self):
        self.assertEqual({p.stem for p in DATA.glob("*.csv")}, set(FIELDS))
        for name, expected in FIELDS.items():
            with self.subTest(table=name):
                fields, rows = read_table(DATA, name)
                self.assertEqual(fields, expected)
                self.assertTrue(rows)
                self.assertTrue(all(None not in row and None not in row.values() for row in rows))

    def test_related_source_records(self):
        _, records = read_table(DATA, 'relay_reports')
        relays = {row['report']: row for row in records}
        self.assertNotEqual(relays['R1']['block'], relays['R3']['block'])
        self.assertEqual(relays['R1']['sequence'], relays['R6']['sequence'])
        self.assertNotEqual(relays['R1']['path'], relays['R6']['path'])


if __name__ == "__main__":
    unittest.main()
