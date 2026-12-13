# local-rag-lite

Private local document retrieval with zero-dependency TF-IDF, transparent chunks and source citations.

![CI](https://github.com/piolpro/local-rag-lite/actions/workflows/ci.yml/badge.svg)
![Python](https://img.shields.io/badge/python-3.9%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)

`local-rag-lite` is a small retrieval layer for notes, markdown, source code and text files. It does not send documents to a cloud service and does not hide retrieval behind a vector database: every result includes score, source path and chunk index.

## Features

- Zero-dependency TF-IDF retrieval
- Recursive text/markdown/code indexing
- Adjustable chunk size and overlap
- Citation-friendly JSON output
- Suitable as a small local RAG baseline

## Install

```bash
pip install .
```

For development, clone the repository and run it directly:

```bash
python -m pip install -e .
```

## Quick start

```bash
local-rag-lite query docs/ "How do I rotate API keys?" --limit 5
```

## Test

```bash
python -m unittest discover -s tests -v
```

The core library uses only the Python standard library unless explicitly documented otherwise.

## License

MIT. See [LICENSE](LICENSE).
