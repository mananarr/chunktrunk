"""Loader protocol: the interface every file-format plugin implements.

Pipeline position: first stage. A loader knows ONE format and returns a Document;
nothing downstream may know what a PDF (or DOCX, HTML, ...) is. Adding a format means
adding one loader module and registering it, with no changes elsewhere.
"""

from __future__ import annotations

# Path: loaders take filesystem paths.
from pathlib import Path

# Protocol/runtime_checkable: structural typing for plugins.
from typing import Protocol, runtime_checkable

# Document: what every loader returns.
from chunktrunk.models.document import Document


class LoaderError(Exception):
    """Raised when a file cannot be loaded at all (missing, corrupt, encrypted).

    Problems with a single page are NOT errors: loaders record a warning in
    ``Document.warnings`` and continue (PLAN.md D15).
    """


@runtime_checkable
class Loader(Protocol):
    """A file-format plugin."""

    @property
    def name(self) -> str:
        """Short loader name, e.g. ``"pdf"``."""
        ...

    @property
    def extensions(self) -> tuple[str, ...]:
        """Lower-case file extensions handled, with the dot, e.g. ``(".pdf",)``."""
        ...

    def can_load(self, path: Path) -> bool:
        """Return True if this loader can handle ``path`` (extension check, optional sniff)."""
        ...

    def load(self, path: Path) -> Document:
        """Read ``path`` and return a Document.

        Raises:
            LoaderError: if the file cannot be read at all.
        """
        ...
