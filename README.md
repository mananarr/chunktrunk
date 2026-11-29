# chunktrunk

Structure-aware, **adaptive** document chunking for RAG.

chunktrunk loads a document into a typed element model, profiles it with cheap signals,
and routes each section to the chunking strategy that fits, without running every
strategy. Every chunk carries its page, character offsets, element type and section path,
so it can be traced back to the source.

> **Status: early development (pre-0.1.0).** The architecture and module skeletons are in
> place; the implementation is in progress. The API below is the target, not yet working.

## Goals

- **Adaptive:** per-document and per-section strategy routing, with `explain=True` to show why.
- **Structure-aware:** rebuilds a table-of-contents-like hierarchy from layout when none exists
  and attaches `section_path` to every chunk.
- **Lightweight:** minimal permissive core dependencies; heavy features are optional extras.
- **Deterministic:** no LLM or API key needed for core features; same input gives same chunks.
- **Measurable:** a built-in evaluator for structural quality (and, later, retrieval metrics).

## Planned usage (v0.1.0)

```python
from chunktrunk import chunk

chunks = chunk("report.pdf")
for c in chunks[:3]:
    print(c.strategy, c.section_path, c.token_count)

# See why each strategy was chosen
from chunktrunk.config import ChunkConfig
from chunktrunk.pipeline import chunk_document

result = chunk_document("report.pdf", ChunkConfig(explain=True))
print(result.explain.render())
```

## Install (from source)

```bash
pip install -e .            # core
pip install -e ".[dev]"     # development tools
```

Optional extras (as features land): `tokenizers`, `pdfium`, `ocr`, `semantic`, `llm`,
`docling`, `fast`, `docx`, `html`, `pptx`.

## Known limitations (v0.1.0)

- Digital (text-layer) PDFs only; scanned pages need OCR (planned).
- Text only: tables, code, key-value forms and images are treated as plain text for now.
- Single-column reading order.

## Project layout

```
src/chunktrunk/
  models/      Document, Element types, Section, Chunk
  loaders/     file-format plugins (PDF first)
  structure/   heading detection, section_path
  profiling/   cheap document/section signals
  routing/     rules, router, explain report
  strategies/  fixed, recursive, hierarchical (more planned)
  splitters/   pluggable text-splitting backends
  tokenizers/  token counting
  evaluation/  structural checks (more planned)
  pipeline.py  chunk() end to end
```

## Development

See [CONTRIBUTING.md](CONTRIBUTING.md). Version history is in [CHANGELOG.md](CHANGELOG.md).

## Acknowledgements

The intrinsic evaluation metrics planned for a later release are inspired by
[ekimetrics/adaptive-chunking](https://github.com/ekimetrics/adaptive-chunking) (MIT).
The idea of rebuilding a table of contents from layout is inspired by IBM's STAIR work.

## License

Apache-2.0. See [LICENSE](LICENSE).
