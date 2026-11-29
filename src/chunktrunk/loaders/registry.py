"""Loader registry: find the right loader for a file.

Pipeline position: the pipeline calls ``get_loader_for(path)``; format modules call
``register_loader`` when imported. In-process registry only for now (PLAN.md D9);
``entry_points`` support can come later for third-party plugins.
"""

from __future__ import annotations

# Path: lookups are by file path/extension.
from pathlib import Path

# Loader: the protocol registered objects satisfy.
from chunktrunk.loaders.base import Loader

# Module-level registry, filled by register_loader. Order = registration order.
_LOADERS: list[Loader] = []


def register_loader(loader: Loader) -> None:
    """Add ``loader`` to the registry.

    Raises:
        ValueError: if a loader with the same ``name`` is already registered.
    """
    # TODO: check duplicates by name, then append.
    raise NotImplementedError


def get_loader_for(path: Path) -> Loader:
    """Return the first registered loader whose ``can_load(path)`` is True.

    Raises:
        LookupError: if no loader accepts the file; the message should list the
            known extensions.
    """
    # TODO: iterate _LOADERS. EDGE: extension matching must be case-insensitive (".PDF").
    # HINT: make sure the built-in PDF loader is registered before the first lookup.
    raise NotImplementedError


def available_loaders() -> list[str]:
    """Return the names of all registered loaders (for error messages and docs)."""
    # TODO: list comprehension over _LOADERS.
    raise NotImplementedError
