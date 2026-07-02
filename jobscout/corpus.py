"""Profile corpus: load markdown files, chunk by heading, BM25 retrieval."""

from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path

from rank_bm25 import BM25Okapi

PROFILE_DIR = Path(__file__).resolve().parent.parent / "profile"


@dataclass
class Chunk:
    source: str
    heading: str
    text: str

    def render(self) -> str:
        return f"[{self.source} :: {self.heading}]\n{self.text.strip()}"


def _tokenize(text: str) -> list[str]:
    return re.findall(r"[a-z0-9+#./-]+", text.lower())


def load_chunks(profile_dir: Path = PROFILE_DIR) -> list[Chunk]:
    """Split each profile markdown file into chunks on ## headings."""
    chunks: list[Chunk] = []
    for path in sorted(profile_dir.glob("*.md")):
        heading = path.stem
        buf: list[str] = []
        for line in path.read_text(encoding="utf-8").splitlines():
            if line.startswith("## "):
                if buf and "".join(buf).strip():
                    chunks.append(Chunk(path.stem, heading, "\n".join(buf)))
                heading = line[3:].strip()
                buf = []
            else:
                buf.append(line)
        if buf and "".join(buf).strip():
            chunks.append(Chunk(path.stem, heading, "\n".join(buf)))
    return chunks


class Retriever:
    """BM25 retrieval over profile chunks."""

    def __init__(self, chunks: list[Chunk] | None = None):
        self.chunks = chunks if chunks is not None else load_chunks()
        self._bm25 = BM25Okapi(
            [_tokenize(c.heading + " " + c.text) for c in self.chunks]
        )

    def top(self, query: str, k: int = 6) -> list[Chunk]:
        scores = self._bm25.get_scores(_tokenize(query))
        ranked = sorted(range(len(scores)), key=lambda i: scores[i], reverse=True)
        return [self.chunks[i] for i in ranked[:k] if scores[i] > 0]


def full_corpus_text(profile_dir: Path = PROFILE_DIR) -> str:
    """The whole profile, concatenated — stable across calls, so it's cacheable."""
    parts = []
    for path in sorted(profile_dir.glob("*.md")):
        parts.append(f"<file name=\"{path.name}\">\n{path.read_text(encoding='utf-8')}\n</file>")
    return "\n\n".join(parts)
