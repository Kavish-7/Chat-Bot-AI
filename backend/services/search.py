
from backend.services.embedding import get_embedding
from backend.services.vector_store import collection


def search_documents(
    question: str,
    top_k: int = 3,
    document_hash: str | None = None
) -> list[str]:

    if not question or not question.strip():
        return []

    total = collection.count()

    if total == 0:
        return []

    question_vector = get_embedding(question)

    query_args = {
        "query_embeddings": [question_vector],
        "n_results": min(top_k, total)
    }

    if document_hash:
        query_args["where"] = {
            "document_hash": document_hash
        }

    results = collection.query(**query_args)

    documents = results.get("documents")

    if not documents or not documents[0]:
        return []

    return documents[0]
