import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from check_links import errors


class LinkTests(unittest.TestCase):
    def test_broken_then_fixed(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "docs").mkdir()
            (root / "docs/guia.md").write_text(
                "[manual](../manual%20TI.md#uso)\n\n"
                "![foto](foto.png)\n\n"
                "`[exemplo](inexistente.md)` [web](https://example.com)\n"
            )
            self.assertEqual(len(list(errors(root))), 2)
            (root / "manual TI.md").touch()
            (root / "docs/foto.png").touch()
            self.assertEqual(list(errors(root)), [])

    def test_outside_repository(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "README.md").write_text("[fora](../)")
            self.assertEqual(len(list(errors(root))), 1)
