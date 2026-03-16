from pathlib import Path

try:
    import fitz  # PyMuPDF
except ImportError as exc:
    fitz = None  # type: ignore[assignment]
    _PYMUPDF_IMPORT_ERROR = exc

try:
    import pdfplumber
except ImportError:
    pdfplumber = None  # type: ignore[assignment]


def _extract_text_with_pymupdf(pdf_path: str) -> str:
    doc = fitz.open(pdf_path)
    lines: list[str] = []

    for page in doc:
        text = page.get_text("text")
        if text:
            lines.append(text)

    return "\n".join(lines)


def _extract_text_with_pdfplumber(pdf_path: str) -> str:
    lines: list[str] = []
    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            text = page.extract_text() or ""
            if text:
                lines.append(text)
    return "\n".join(lines)


def extract_text_from_pdf(pdf_path: str) -> str:
    """Extract raw text from a PDF.

    Prefer PyMuPDF when available; fall back to pdfplumber.
    """
    if fitz is not None:
        return _extract_text_with_pymupdf(pdf_path)

    if pdfplumber is not None:
        return _extract_text_with_pdfplumber(pdf_path)

    raise ImportError(
        "PDF ingestion requires PyMuPDF (`pip install PyMuPDF`) or pdfplumber (`pip install pdfplumber`). "
        "If you have a conflicting `fitz` package installed, uninstall it first (`pip uninstall fitz`)."
    )

    
def save_upload_file(upload_file, destination: str) -> str:
    """Save a FastAPI UploadFile to disk."""
    dst_path = Path(destination)
    dst_path.parent.mkdir(parents=True, exist_ok=True)
    with dst_path.open("wb") as f:
        f.write(upload_file.file.read())
    return str(dst_path)

    for page in doc:
        text = page.get_text("text")
        if text:
            lines.append(text)

    return "\n".join(lines)


def save_upload_file(upload_file, destination: str) -> str:
    """Save a FastAPI UploadFile to disk."""
    dst_path = Path(destination)
    dst_path.parent.mkdir(parents=True, exist_ok=True)
    with dst_path.open("wb") as f:
        f.write(upload_file.file.read())
    return str(dst_path)
