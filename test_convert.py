from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
import unittest
from convert import convert


class ConversionTest(unittest.TestCase):
    def test_preserves_extensions_and_existing_files(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = root / "input"
            source.mkdir()
            target = root / "out"
            for name in ("doc.html", "doc.txt"):
                (source / name).write_text("test")
            stub = SimpleNamespace(convert=lambda path: SimpleNamespace(text_content="converted"))
            self.assertEqual(convert(source, target, stub), 0)
            self.assertEqual(len(list(target.glob("*.md"))), 2)
            self.assertEqual(convert(source, target, stub), 1)
            with self.assertRaises(ValueError):
                convert(source, source / "out", stub)
