import tempfile
import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from local_rag_lite.core import TfIdfIndex, chunk_text, tokenize

class RagTests(unittest.TestCase):
    def test_tokenize_and_chunk(self):
        self.assertEqual(tokenize("Hello, WORLD_1"), ["hello", "world_1"])
        self.assertGreater(len(chunk_text("x" * 1000, 400, 100)), 2)

    def test_search_ranking(self):
        index = TfIdfIndex()
        index.add("a.md", "rotate api keys using a secrets manager")
        index.add("b.md", "unrelated cooking recipe")
        results = index.search("api key rotation")
        self.assertEqual(results[0]["source"], "a.md")

    def test_chunk_validation(self):
        with self.assertRaises(ValueError):
            chunk_text("x", 10, 10)

if __name__ == "__main__":
    unittest.main()
