"""chunktrunk: structure-aware, adaptive document chunking for RAG.

Public API re-exports. Keep this file thin: only imports and ``__all__``, no logic.
"""

from chunktrunk.config import ChunkConfig
from chunktrunk.models.chunk import Chunk
from chunktrunk.models.document import Document
from chunktrunk.pipeline import ChunkResult, chunk, chunk_document

__all__ = [
    "Chunk",
    "ChunkConfig",
    "ChunkResult",
    "Document",
    "chunk",
    "chunk_document",
]
