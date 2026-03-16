from fastapi import APIRouter, Depends, File, Form, HTTPException, UploadFile, status
from sqlalchemy.orm import Session

from app.models.chunk import Chunk
from app.models.source import Source
from app.repositories.content_repository import ContentRepository
from app.services.chunking_service import chunk_text
from app.services.pdf_service import extract_text_from_pdf, save_upload_file
from app.utils.id_generator import generate_id
from app.utils.text_cleaner import clean_text
from app.database import get_db

router = APIRouter()


@router.post("/ingest", status_code=status.HTTP_201_CREATED)
def ingest_document(
    title: str = Form(...),
    grade: int = Form(...),
    subject: str = Form(...),
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
):
    """Ingest a PDF and store chunked content in the database."""

    if file.content_type not in ("application/pdf",):
        raise HTTPException(status_code=400, detail="Only PDF files are supported")

    source_id = generate_id("SRC")

    # Store uploads in a known directory
    from app.config import settings

    destination = f"{settings.upload_dir}/{subject}_{source_id}.pdf"
    file_path = save_upload_file(file, destination)

    raw_text = extract_text_from_pdf(file_path)
    cleaned = clean_text(raw_text)
    if not cleaned:
        raise HTTPException(status_code=400, detail="No text extracted from PDF")

    chunks = chunk_text(cleaned)

    source = Source(id=source_id, title=title, grade=grade, subject=subject, file_path=file_path)
    repo = ContentRepository(db)
    repo.create_source(source)

    chunk_models: list[Chunk] = []
    for chunk in chunks:
        chunk_id = f"{source_id}_CH_{chunk.chunk_index:03d}"
        chunk_models.append(
            Chunk(
                id=chunk_id,
                source_id=source_id,
                chunk_index=chunk.chunk_index,
                topic=chunk.topic,
                text=chunk.text,
            )
        )

    repo.create_chunks(chunk_models)

    return {
        "source_id": source_id,
        "title": title,
        "subject": subject,
        "grade": grade,
        "chunk_count": len(chunk_models),
    }
