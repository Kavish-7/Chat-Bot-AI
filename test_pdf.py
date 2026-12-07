
from pathlib import Path
from backend.services.pdf_loader import extract_text_from_pdf

# Get the project root directory
BASE_DIR = Path(__file__).resolve().parent

# Build the PDF path
pdf_path = BASE_DIR / "data" / "pdfs" / "sample.pdf"

print("PDF location:", pdf_path)
print("PDF exists:", pdf_path.exists())

if pdf_path.exists():
    text = extract_text_from_pdf(str(pdf_path))

    print("\nEXTRACTED PDF TEXT:")
    print(text)

    print("\nTotal characters:", len(text))
else:
    print("PDF file not found. Check its name and folder.")
