import unittest

from protected import blocks, compare

SAMPLE = b'<!-- USER-LOCK:BEGIN nota -->\nTextul meu  \r\n<!-- USER-LOCK:END nota -->\n'


class ProtectedTests(unittest.TestCase):
    def test_outside_edits_allowed(self):
        self.assertEqual(compare(b'Intro\n' + SAMPLE, b'Afara blocului\n' + SAMPLE + b'Final\n'), 1)

    def test_rejects_content_spaces_and_removal(self):
        for changed in (SAMPLE.replace(b'meu', b'tau'), SAMPLE.replace(b'  ', b' '), b'', SAMPLE.replace(b'\r\n', b'\n')):
            with self.subTest(changed=changed), self.assertRaises(ValueError):
                compare(SAMPLE, changed)

    def test_ignore_markers_in_fenced_examples(self):
        self.assertEqual(blocks(b'```md\n' + SAMPLE + b'```\n'), {})

    def test_rejects_mismatched_or_duplicate_markers(self):
        for bad in (SAMPLE.replace(b'END nota', b'END alta'), SAMPLE+SAMPLE, b'<!-- USER-LOCK:BEGIN nota -->\n'):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                blocks(bad)


if __name__ == '__main__':
    unittest.main()
