
from backend.services.pdf_loader import extract_text_from_pdf
from backend.services.chunking import split_text_into_chunks

# Step 1: Extract PDF text
pdf_text = extract_text_from_pdf("data/pdfs/sample.pdf")

# Step 2: Divide extracted text into chunks
chunks = split_text_into_chunks(pdf_text)

# Step 3: Display results
print("PDF extraction completed!")

print("Total characters:", len(pdf_text))

print("Total chunks:", len(chunks))

for i, chunk in enumerate(chunks, start=1):
    print(f"\nChunk {i}:")
    print(chunk[:100])
