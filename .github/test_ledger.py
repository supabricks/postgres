import importlib.util
from pathlib import Path
import unittest

spec = importlib.util.spec_from_file_location('ledger', Path(__file__).with_name('check-ledger.py'))
audit = importlib.util.module_from_spec(spec)
spec.loader.exec_module(audit)


class LedgerTests(unittest.TestCase):
    def test_trailer_is_required_and_must_reference_carried_work(self):
        records = {'PC-0028': 'Category: build', 'PC-0027': 'Category: reference'}
        audit.check_message('Enable CI\n\nPostgres-Change: PC-0028\n', records)
        for message in ('No trailer', 'Change\n\nPostgres-Change: PC-9999\n',
                        'Change\n\nPostgres-Change: PC-0027\n'):
            with self.assertRaises(ValueError):
                audit.check_message(message, records)

    def test_inherited_entries_cannot_be_omitted_or_left_incomplete(self):
        text = ''.join(f'## PC-{i:04d}: fixture\nCategory: hook · Owner: maintainer\n'
                       '**What**: hook\n**Why**: storage\n**Exit plan**: upstream\n'
                       '**Verification**: regression\n\n' for i in range(1, 28))
        self.assertEqual(len(audit.entries(text)), 27)
        for invalid in (text.replace('PC-0001', 'PC-0099'),
                        text + text,
                        text.replace('**What**: hook', '**What**:', 1),
                        text.replace('**Why**: storage', '**Why**: TODO', 1)):
            with self.assertRaises(ValueError):
                audit.entries(invalid)
