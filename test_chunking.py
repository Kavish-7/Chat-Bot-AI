from backend.services.pdf_loader import extract_text_from_pdf
from backend.services.chunking import split_text_into_chunks

# Extract PDF text
text = extract_text_from_pdf("data/pdfs/sample.pdf")

# Divide text into chunks
chunks = split_text_into_chunks(text)

print("Total chunks:", len(chunks))

for i, chunk in enumerate(chunks, start=1):
    print(f"\nCHUNK {i}")
    print(chunk[:100])