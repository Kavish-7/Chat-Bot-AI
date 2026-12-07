
import hashlib
from pathlib import Path

from backend.services.pdf_loader import extract_text_from_pdf
from backend.services.chunking import split_text_into_chunks
from backend.services.embedding import get_embeddings
from backend.services.vector_store import (
    store_chunks,
    is_document_indexed
)


def calculate_file_hash(pdf_path: str) -> str:

    sha256 = hashlib.sha256()

    with open(pdf_path, "rb") as file:

        for block in iter(
            lambda: file.read(1024 * 1024), b""
        ):
            sha256.update(block)

    return sha256.hexdigest()


def ingest_pdf(pdf_path: str) -> dict:

    path = Path(pdf_path)

    if not path.exists():
        raise FileNotFoundError(f"PDF not found: {path}")

    document_hash = calculate_file_hash(str(path))

    # Step 1: Check existing document
    if is_document_indexed(document_hash):

        return {
            "status": "already_indexed",
            "filename": path.name,
            "message": "PDF already exists. No re-embedding required."
        }

    # Step 2: Extract PDF text
    print("\n[1/4] Extracting PDF text...")

    pdf_text = extract_text_from_pdf(str(path))

    # Step 3: Chunk text
    print("[2/4] Creating chunks...")

    chunks = split_text_into_chunks(pdf_text)

    if not chunks:
        raise ValueError("No chunks generated from PDF")

    # Step 4: Generate embeddings
    print("[3/4] Generating embeddings...")

    embeddings = get_embeddings(chunks)

    # Step 5: Store permanently
    print("[4/4] Saving to ChromaDB...")

    total = store_chunks(
        chunks=chunks,
        embeddings=embeddings,
        document_hash=document_hash,
        source_name=path.name
    )

    return {
        "status": "success",
        "filename": path.name,
        "document_hash": document_hash,
        "total_chunks": len(chunks),
        "total_database_records": total,
        "message": "PDF indexed successfully."
    }
