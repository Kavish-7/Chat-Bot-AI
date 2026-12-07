
import time
import logging
import requests

OLLAMA_EMBED_URL = "http://localhost:11434/api/embed"

EMBEDDING_MODEL = "nomic-embed-text"

session = requests.Session()


def get_embeddings(texts: list[str]) -> list[list[float]]:

    if not texts:
        return []

    if any(not text or not text.strip() for text in texts):
        raise ValueError("Empty text found in embedding input")

    payload = {
        "model": EMBEDDING_MODEL,
        "input": texts,
        "keep_alive": "10m"
    }

    start_time = time.perf_counter()

    try:

        response = session.post(
            OLLAMA_EMBED_URL,
            json=payload,
            timeout=(5, 300)
        )

        response.raise_for_status()

        result = response.json()

        embeddings = result.get("embeddings")

        if not embeddings or len(embeddings) != len(texts):
            raise ValueError(
                "Embedding count does not match input count"
            )

        elapsed = time.perf_counter() - start_time

        print("\n========== EMBEDDING PERFORMANCE ==========")
        print(f"Model: {EMBEDDING_MODEL}")
        print(f"Texts embedded: {len(texts)}")
        print(f"Time taken: {elapsed:.3f}s")
        print("===========================================\n")

        return embeddings

    except requests.RequestException as error:

        logging.exception("Embedding request failed")

        raise RuntimeError(
            f"Unable to generate embeddings: {error}"
        ) from error


def get_embedding(text: str) -> list[float]:

    return get_embeddings([text])[0]