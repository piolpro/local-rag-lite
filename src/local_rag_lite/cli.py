import argparse
import json
import sys
from .core import TfIdfIndex


def main(argv=None):
    parser = argparse.ArgumentParser(prog="local-rag-lite")
    sub = parser.add_subparsers(dest="command", required=True)
    query = sub.add_parser("query")
    query.add_argument("root")
    query.add_argument("question")
    query.add_argument("--limit", type=int, default=5)
    query.add_argument("--chunk-size", type=int, default=900)
    query.add_argument("--overlap", type=int, default=150)
    args = parser.parse_args(argv)
    if not 0 <= args.overlap < args.chunk_size:
        parser.error("--overlap must be nonnegative and smaller than --chunk-size")
    index = TfIdfIndex()
    index.add_documents(args.root, args.chunk_size, args.overlap)
    print(json.dumps(index.search(args.question, args.limit), indent=2))
    return 0

if __name__ == "__main__":
    sys.exit(main())
