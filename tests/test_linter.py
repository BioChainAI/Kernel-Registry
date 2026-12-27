import json
import unittest
from pathlib import Path

from kernel_registry.linter import FIELD_RANGES, validate_candidate

ROOT = Path(__file__).resolve().parents[1]
BASE = {'status': 'CANDIDATE', 'form_id': 15, 'coder_hash': 'a', 'test_vectors_hash': 'b'}


def check(*fields, **over):
    return validate_candidate({**BASE, 'fields': [{'lsb': a, 'width': w} for a, w in fields], **over})


class Linter(unittest.TestCase):
    def test_ranges_match_the_tile_spec(self):
        spec = json.loads((ROOT / '00_Ontology_Core/base_64bit_tile.json').read_text())
        self.assertEqual([(f['name'], f['lsb'], f['lsb'] + f['width'] - 1) for f in spec['fixed_fields']], FIELD_RANGES)
        self.assertEqual(FIELD_RANGES[-1], ('form_id', 60, 63))
        self.assertEqual(sorted(b for _, lo, hi in FIELD_RANGES for b in range(lo, hi + 1)), list(range(64)))

    def test_only_core_and_gate_are_writable(self):
        self.assertTrue(check((0, 32), (44, 8))[0])
        writable = [b for b in range(64) if check((b, 1))[0]]
        self.assertEqual(writable, [*range(32), *range(44, 52)])

    def test_form_id_and_old_gate_position_are_refused(self):
        for lsb, width in ((60, 4), (40, 4), (48, 8), (0, 59)):
            self.assertEqual(check((lsb, width)), (False, 'fixed_header_overwrite'))

    def test_other_rules_still_hold(self):
        self.assertEqual(check((0, 8), (4, 8)), (False, 'field_overlap'))
        self.assertEqual(check((60, 5)), (False, 'field_out_of_bounds'))
        self.assertEqual(check((0, 8), status='PROVEN'), (False, 'self_certification_forbidden'))
        self.assertEqual(check((0, 8), form_id=3, overrides_canonical_form=True), (False, 'canonical_override_forbidden'))
        self.assertEqual(check((0, 8), coder_hash=''), (False, 'missing_provenance'))

    def test_shipped_example_passes(self):
        example = json.loads((ROOT / '01_Incubator_Experimental/example_manifold_codex.json').read_text())
        self.assertTrue(validate_candidate(example)[0])


if __name__ == '__main__':
    unittest.main()
