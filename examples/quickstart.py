"""Quickstart: chunk a PDF and print what the router decided.

Run after the pipeline is implemented::

    python examples/quickstart.py path/to/file.pdf
"""

import sys

from chunktrunk.config import ChunkConfig
from chunktrunk.pipeline import chunk_document


def main() -> None:
    path = sys.argv[1] if len(sys.argv) > 1 else "tests/data/simple_report.pdf"
    result = chunk_document(path, ChunkConfig(explain=True))

    print(f"{len(result.chunks)} chunks\n")
    if result.explain is not None:
        print(result.explain.render(), "\n")

    for chunk in result.chunks[:5]:
        print(f"[{chunk.strategy}] p{chunk.page_start} {' > '.join(chunk.section_path)}")
        print(f"  {chunk.token_count} tokens: {chunk.text[:100]!r}\n")


if __name__ == "__main__":
    main()
