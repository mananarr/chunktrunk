"""Generate the small, deterministic fixture PDFs used by the test suite.

Run once (the output is committed to ``tests/data/``)::

    pip install -e ".[fixtures]"
    python scripts/make_fixtures.py

Fixtures:
    simple_report.pdf   large bold headings (font-size signal) + a PDF outline
    numbered_paper.pdf  numbered bold headings at BODY size (numbering signal), no outline
    no_structure.pdf    long plain text: no headings, no outline

Output is deterministic (fixed random seed, ``rl_config.invariant``) so the files, and
therefore their ``doc_id`` hashes, do not change between runs.
"""

from __future__ import annotations

import random
from pathlib import Path
from typing import Any

from reportlab import rl_config
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.platypus import PageBreak, Paragraph, SimpleDocTemplate, Spacer

rl_config.invariant = 1  # no timestamps/ids in the PDF bytes

OUT_DIR = Path(__file__).resolve().parent.parent / "tests" / "data"

WORDS = [
    "retrieval",
    "chunk",
    "document",
    "section",
    "system",
    "model",
    "query",
    "vector",
    "index",
    "token",
    "context",
    "semantic",
    "structure",
    "table",
    "heading",
    "paragraph",
    "source",
    "evidence",
    "answer",
    "corpus",
    "window",
    "boundary",
    "sentence",
    "overlap",
    "metadata",
    "pipeline",
    "strategy",
    "score",
    "quality",
    "signal",
    "layout",
]

BODY = ParagraphStyle("Body", parent=getSampleStyleSheet()["BodyText"], fontSize=11, leading=15)
H1_BIG = ParagraphStyle("H1Big", parent=BODY, fontName="Helvetica-Bold", fontSize=20, leading=26)
H2_BIG = ParagraphStyle("H2Big", parent=BODY, fontName="Helvetica-Bold", fontSize=15, leading=20)
H_BODY_SIZE = ParagraphStyle("HBody", parent=BODY, fontName="Helvetica-Bold", fontSize=11)


def sentence(rng: random.Random) -> str:
    """Return one pseudo-random sentence ending with a period."""
    words = [rng.choice(WORDS) for _ in range(rng.randint(8, 16))]
    return (" ".join(words)).capitalize() + "."


def paragraph(rng: random.Random, n_sentences: int) -> str:
    """Return a paragraph of ``n_sentences`` sentences."""
    return " ".join(sentence(rng) for _ in range(n_sentences))


class OutlineDoc(SimpleDocTemplate):
    """SimpleDocTemplate that adds PDF outline entries for flowables tagged ``_outline``."""

    def afterFlowable(self, flowable: Any) -> None:  # noqa: N802 (reportlab hook name)
        """Register headings in the PDF outline (bookmarks)."""
        level = getattr(flowable, "_outline_level", None)
        if level is None:
            return
        key = f"h{self.page}-{id(flowable)}"
        self.canv.bookmarkPage(key)
        self.canv.addOutlineEntry(flowable.getPlainText(), key, level=level, closed=False)


def build_simple_report(path: Path) -> None:
    """Report with big bold headings and an outline."""
    rng = random.Random(1)
    story: list[Any] = []
    for chapter in range(1, 4):
        h1 = Paragraph(f"Chapter {chapter} Overview", H1_BIG)
        h1._outline_level = 0  # type: ignore[attr-defined]
        story += [h1, Spacer(1, 8)]
        for section in range(1, 3):
            h2 = Paragraph(f"Section {chapter}.{section} Details", H2_BIG)
            h2._outline_level = 1  # type: ignore[attr-defined]
            story += [h2, Spacer(1, 6)]
            for _ in range(4):
                story += [Paragraph(paragraph(rng, 5), BODY), Spacer(1, 6)]
        story.append(PageBreak())
    OutlineDoc(str(path), pagesize=A4, title="Simple Report").build(story)


def build_numbered_paper(path: Path) -> None:
    """Paper with numbered bold headings at body size and no outline."""
    rng = random.Random(2)
    story: list[Any] = []
    titles = ["Introduction", "Method", "Results", "Discussion"]
    for number, title in enumerate(titles, start=1):
        story += [Paragraph(f"{number} {title}", H_BODY_SIZE), Spacer(1, 6)]
        for sub in range(1, 3):
            story += [Paragraph(f"{number}.{sub} Part {sub}", H_BODY_SIZE), Spacer(1, 6)]
            for _ in range(3):
                story += [Paragraph(paragraph(rng, 6), BODY), Spacer(1, 6)]
    SimpleDocTemplate(str(path), pagesize=A4, title="Numbered Paper").build(story)


def build_no_structure(path: Path) -> None:
    """Long plain text with no headings and no outline."""
    rng = random.Random(3)
    story: list[Any] = []
    for _ in range(40):
        story += [Paragraph(paragraph(rng, 7), BODY), Spacer(1, 6)]
    SimpleDocTemplate(str(path), pagesize=A4, title="No Structure").build(story)


def main() -> None:
    """Write all fixtures into ``tests/data/``."""
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    build_simple_report(OUT_DIR / "simple_report.pdf")
    build_numbered_paper(OUT_DIR / "numbered_paper.pdf")
    build_no_structure(OUT_DIR / "no_structure.pdf")
    print(f"Wrote fixtures to {OUT_DIR}")


if __name__ == "__main__":
    main()
