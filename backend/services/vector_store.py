
import chromadb
from pathlib import Path


# ==========================================
# 1. DATABASE CONFIGURATION
# ==========================================

# Locate the main Miru project directory
BASE_DIR = Path(__file__).resolve().parents[2]

# Permanent ChromaDB storage location
DB_PATH = BASE_DIR / "data" / "chroma_db"

# Create database directory if it does not exist
DB_PATH.mkdir(parents=True, exist_ok=True)


# ==========================================
# 2. CREATE PERSISTENT CLIENT
# ==========================================

client = chromadb.PersistentClient(
    path=str(DB_PATH)
)


# ==========================================
# 3. CREATE OR ACCESS COLLECTION
# ==========================================

collection = client.get_or_create_collection(
    name="qwen_documents",
    metadata={
        "hnsw:space": "cosine"
    }
)


# ==========================================
# 4. CHECK EXISTING DOCUMENT
# ==========================================

def is_document_indexed(document_hash: str) -> bool:

    result = collection.get(
        where={
            "document_hash": document_hash
        },
        limit=1
    )

    return len(result.get("ids", [])) > 0


# ==========================================
# 5. STORE DOCUMENT CHUNKS
# ==========================================

def store_chunks(
    chunks: list[str],
    embeddings: list[list[float]],
    document_hash: str,
    source_name: str
) -> int:

    # Validate input
    if len(chunks) != len(embeddings):
        raise ValueError(
            "Chunks and embeddings count must match"
        )

    if not chunks:
        return collection.count()

    # Prevent duplicate PDF storage
    if is_document_indexed(document_hash):

        print("Document already exists in ChromaDB.")

        return collection.count()

    # Generate unique IDs for every chunk
    ids = [
        f"{document_hash}_{i}"
        for i in range(len(chunks))
    ]

    # Create metadata for each chunk
    metadatas = [
        {
            "document_hash": document_hash,
            "source_name": source_name,
            "chunk_index": i
        }
        for i in range(len(chunks))
    ]

    # Store chunks, vectors and metadata
    collection.add(
        ids=ids,
        documents=chunks,
        embeddings=embeddings,
        metadatas=metadatas
    )

    print(
        f"Successfully stored {len(chunks)} chunks."
    )

    return collection.count()


# ==========================================
# 6. GET DATABASE INFORMATION
# ==========================================

def get_database_info() -> dict:

    return {
        "database_path": str(DB_PATH),
        "collection_name": collection.name,
        "total_chunks": collection.count()
    }
