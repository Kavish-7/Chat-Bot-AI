
from backend.services.search import search_documents


if __name__ == "__main__":

    print("========== QWEN AI RETRIEVAL TEST ==========")

    question = input("\nEnter your question: ")

    results = search_documents(
        question=question,
        top_k=3
    )

    print("\n========== RETRIEVED CHUNKS ==========")

    for i, chunk in enumerate(results, start=1):

        print(f"\n--- CHUNK {i} ---")
        print(chunk)

    print("\nTotal retrieved chunks:", len(results))

    print("===========================================")
