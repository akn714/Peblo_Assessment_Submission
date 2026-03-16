import re


def clean_text(raw: str) -> str:
    """Clean extracted text for chunking.

    Removes page numbers, headers/footers, extra whitespace.
    """

    # Remove common page number patterns (e.g., "1", "Page 1", "1/10")
    raw = re.sub(r"(?m)^\s*(?:page\s*)?\d+(?:/\d+)?\s*$", "", raw, flags=re.IGNORECASE)

    # Collapse repeated whitespace and remove extra newlines
    raw = re.sub(r"\s+", " ", raw)

    # Remove any remaining isolated headers/footers (heuristic)
    raw = re.sub(r"(?m)^[\t ]{0,3}[A-Z][A-Za-z0-9 \-]{3,50}$", "", raw)

    return raw.strip()
