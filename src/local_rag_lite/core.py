import math
import os
import re
from collections import Counter

TOKEN_RE = re.compile(r"[A-Za-z0-9_]+")
TEXT_EXTENSIONS = {".txt", ".md", ".py", ".js", ".ts", ".json", ".yaml", ".yml", ".toml", ".rs", ".go"}


def tokenize(text):
    return TOKEN_RE.findall(text.lower())


def chunk_text(text, size=900, overlap=150):
    if size <= 0 or not 0 <= overlap < size:
        raise ValueError("size must be positive and overlap must be between zero and size - 1")
    chunks = []
    start = 0
    while start < len(text):
        chunks.append(text[start:start + size])
        if start + size >= len(text):
            break
        start += size - overlap
    return chunks or [""]


def iter_documents(root):
    for current, dirs, files in os.walk(root):
        dirs[:] = [d for d in dirs if d not in {".git", "node_modules", ".venv", "__pycache__"}]
        for name in sorted(files):
            if os.path.splitext(name)[1].lower() in TEXT_EXTENSIONS:
                path = os.path.join(current, name)
                with open(path, encoding="utf-8", errors="replace") as handle:
                    yield os.path.relpath(path, root).replace(os.sep, "/"), handle.read()

class TfIdfIndex:
    def __init__(self):
        self.chunks = []
        self.docfreq = Counter()
        self.vectors = []

    def add(self, source, text, chunk_index=0):
        tokens = tokenize(text)
        counts = Counter(tokens)
        self.chunks.append({"source": source, "chunk": chunk_index, "text": text, "tokens": len(tokens)})
        self.vectors.append(counts)
        for token in counts:
            self.docfreq[token] += 1

    def add_documents(self, root, size=900, overlap=150):
        for source, text in iter_documents(root):
            for index, chunk in enumerate(chunk_text(text, size, overlap)):
                self.add(source, chunk, index)

    def score(self, query, vector):
        tokens = tokenize(query)
        if not tokens:
            return 0.0
        total_docs = max(1, len(self.vectors))
        score = 0.0
        for token in tokens:
            tf = vector.get(token, 0)
            if not tf:
                continue
            idf = math.log((1 + total_docs) / (1 + self.docfreq.get(token, 0))) + 1
            score += tf * idf
        norm = math.sqrt(sum(v * v for v in vector.values())) or 1.0
        return score / norm

    def search(self, query, limit=5):
        results = []
        for chunk, vector in zip(self.chunks, self.vectors):
            score = self.score(query, vector)
            if score > 0:
                results.append({"score": score, "source": chunk["source"], "chunk": chunk["chunk"], "text": chunk["text"]})
        results.sort(key=lambda x: (-x["score"], x["source"], x["chunk"]))
        return results[:limit]
