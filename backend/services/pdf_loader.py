
from pathlib import Path
from pypdf import PdfReader


def extract_text_from_pdf(pdf_path: str) -> str:

    path = Path(pdf_path)

    if not path.exists():
        raise FileNotFoundError(f"PDF not found: {path}")

    if path.suffix.lower() != ".pdf":
        raise ValueError("Only PDF files are supported")

    reader = PdfReader(str(path))

    extracted_pages = []

    for page_number, page in enumerate(reader.pages, start=1):

        page_text = page.extract_text() or ""

        if page_text.strip():
            extracted_pages.append(
                f"\n--- Page {page_number} ---\n{page_text}"
            )

    if not extracted_pages:
        raise ValueError(
            "No readable text found in PDF. "
            "The document may require OCR."
        )

    return "\n".join(extracted_pages)
