from pathlib import Path

from backend.services.ingestion import ingest_pdf

# Main project directory
BASE_DIR = Path(__file__).resolve().parent

# PDF location
PDF_PATH = BASE_DIR / "data" / "pdfs" / "sample.pdf"


if __name__ == "__main__":

    print("========== QWEN AI PDF INGESTION ==========")

    print("PDF location:", PDF_PATH)
    print("PDF exists:", PDF_PATH.exists())

    if not PDF_PATH.exists():
        raise FileNotFoundError(
            f"PDF not found: {PDF_PATH}"
        )

    result = ingest_pdf(str(PDF_PATH))

    print("\nINGESTION RESULT")

    for key, value in result.items():
        print(f"{key}: {value}")

    print("===========================================")