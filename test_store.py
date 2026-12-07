
from backend.services.pdf_loader import extract_text_from_pdf
from backend.services.chunking import split_text_into_chunks
from backend.services.embedding import get_embedding
from backend.services.vector_store import store_chunks

# 1. Extract PDF text
pdf_text = extract_text_from_pdf("data/pdfs/sample.pdf")

# 2. Split text into chunks
chunks = split_text_into_chunks(pdf_text)

print("Total chunks:", len(chunks))

# 3. Generate embeddings for all chunks
embeddings = []

for i, chunk in enumerate(chunks, start=1):
    vector = get_embedding(chunk)
    embeddings.append(vector)
    print(f"Embedded chunk {i}")

# 4. Store chunks and embeddings in ChromaDB
total = store_chunks(chunks, embeddings)

print("\nStorage successful!")
print("Total records in ChromaDB:", total)
