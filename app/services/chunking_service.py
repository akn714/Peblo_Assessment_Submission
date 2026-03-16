from __future__ import annotations

from typing import List

from app.config import settings


class Chunk:
    def __init__(self, source_id: str, chunk_index: int, topic: str | None, text: str):
        self.source_id = source_id
        self.chunk_index = chunk_index
        self.topic = topic
        self.text = text


def chunk_text(text: str) -> List[Chunk]:
    """Split text into chunks in the range specified by settings."""
    words = text.split()
    min_size = settings.chunk_min_words
    max_size = settings.chunk_max_words

    chunks: list[Chunk] = []
    cursor = 0
    chunk_index = 1

    while cursor < len(words):
        # Take a slice between min_size and max_size
        end = min(cursor + max_size, len(words))
        candidate = words[cursor:end]

        # If remaining is smaller than min_size, append to last chunk
        if len(candidate) < min_size and chunks:
            chunks[-1].text += " " + " ".join(candidate)
            break

        chunk_text = " ".join(candidate)
        chunks.append(Chunk(source_id="", chunk_index=chunk_index, topic=None, text=chunk_text))
        chunk_index += 1
        cursor = end

    return chunks
