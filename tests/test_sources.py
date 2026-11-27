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
    'relay_reports': ['report', 'known', 'path', 'direction', 'sequence', 'chain', 'block', 'outcome', 'receipt_block'],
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
        _, records = read_table(DATA, 'blocks')
        blocks = {row['hash']: row for row in records}
        _, records = read_table(DATA, 'channels')
        channels = {row['path']: row for row in records}
        self.assertNotEqual(relays['R1']['receipt_block'], relays['R3']['receipt_block'])
        self.assertFalse(relays['R2']['receipt_block'])
        self.assertLess(int(blocks[relays['R3']['receipt_block']]['height']),
                        int(blocks[relays['R2']['block']]['height']))
        self.assertEqual(relays['R1']['sequence'], relays['R6']['sequence'])
        self.assertNotEqual(relays['R1']['path'], relays['R6']['path'])
        _, packet_rows = read_table(DATA, 'packets')
        packets = {(row['path'], row['direction'], row['sequence']): row for row in packet_rows}
        self.assertEqual(blocks['a102f']['parent'], blocks['a102']['parent'])
        self.assertLess(packets['old-1', 'out', '10']['at'], channels['old-1']['closed_at'])
        self.assertGreater(packets['old-1', 'return', '3']['at'], channels['old-1']['closed_at'])
        self.assertGreater(packets['old-1', 'out', '11']['at'], channels['old-1']['closed_at'])
        self.assertEqual(packets['old-1', 'out', '11']['block'], packets['new-2', 'out', '8']['block'])


if __name__ == "__main__":
    unittest.main()
