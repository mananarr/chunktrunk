"""Pipeline facade: ``chunk("file.pdf")`` runs every stage end to end.

Stages (see PLAN.md section 1):

    load -> structure -> sections -> profile -> route -> chunk (-> fallback trial) -> result

This module is glue only. It builds shared state ONCE (tokenizer, splitter, strategy
instances), calls each stage in order, and returns the chunks plus the optional explain
report. No chunking logic belongs here.

Design decision to confirm (PLAN.md): ``chunk()`` returns ``list[Chunk]`` for convenience;
``chunk_document()`` returns a ``ChunkResult`` that also carries the Document and the
ExplainReport. With ``explain=True`` use ``chunk_document``.
"""

from __future__ import annotations

# dataclass: ChunkResult.
from dataclasses import dataclass

# Path/PathLike: accept str or Path inputs.
from pathlib import Path

# ChunkConfig: all options.
from chunktrunk.config import ChunkConfig

# Models: result contents.
from chunktrunk.models.chunk import Chunk
from chunktrunk.models.document import Document

# ExplainReport: optional part of the result.
from chunktrunk.routing.explain import ExplainReport


@dataclass(frozen=True, slots=True, kw_only=True)
class ChunkResult:
    """Everything a run produces.

    Attributes:
        chunks: All chunks in document order.
        document: The loaded + structured Document (chunk offsets point into its text).
        explain: Routing explanation, present only when ``config.explain`` is True.
    """

    chunks: tuple[Chunk, ...]
    document: Document
    explain: ExplainReport | None = None


def load_document(path: str | Path) -> Document:
    """Load a file with the registered loader for its extension.

    Raises:
        FileNotFoundError: if ``path`` does not exist.
        LookupError: if no loader supports the extension.
        LoaderError: if the file cannot be read.
    """
    # TODO: get_loader_for(Path(path)).load(path).
    raise NotImplementedError


def chunk_document(path: str | Path, config: ChunkConfig | None = None) -> ChunkResult:
    """Run the full pipeline on one file.

    Args:
        path: File to chunk.
        config: Options; defaults to ``ChunkConfig()``.

    Returns:
        ChunkResult with chunks, the Document and (if requested) the ExplainReport.
    """
    # TODO: 1 config default  2 tokenizer + splitter  3 load_document  4 apply_structure
    # 5 split_into_sections  6 profile_document  7 Router.route_document
    # 8 for each section: chunk with the chosen strategy; on low confidence and
    #   config.fallback, Router.choose_by_trial  9 build ExplainReport if config.explain.
    # HINT: build strategy instances once and cache them by name.
    raise NotImplementedError


def chunk(path: str | Path, config: ChunkConfig | None = None, **overrides: object) -> list[Chunk]:
    """Convenience wrapper: chunk a file and return just the chunks.

    Args:
        path: File to chunk.
        config: Base options.
        **overrides: Config fields to override for this call, e.g. ``strategy="fixed"``.
    """
    # TODO: config.with_overrides(**overrides) when overrides are given; call chunk_document.
    raise NotImplementedError
