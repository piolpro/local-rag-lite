from contextlib import redirect_stdout
import io
import json
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from contextlib import redirect_stderr
from local_rag_lite.cli import main
from local_rag_lite.core import chunk_text

class ChunkTests(unittest.TestCase):
    def test_negative_overlap_cannot_silently_drop_characters(self):
        with self.assertRaises(ValueError):
            chunk_text("abcd", 2, -1)
        with tempfile.TemporaryDirectory() as tmp, self.assertRaises(SystemExit) as exc, redirect_stderr(io.StringIO()):
            main(["query", tmp, "question", "--overlap", "-1"])
        self.assertEqual(exc.exception.code, 2)
