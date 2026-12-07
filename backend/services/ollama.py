
import time
import logging
import requests

OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL_NAME = "qwen3.5:4b"

session = requests.Session()


def generate_response(messages: list) -> str:

    if not messages:
        raise ValueError("Messages cannot be empty")

    payload = {
        "model": MODEL_NAME,
        "messages": messages,
        "stream": False,
        "think": False,
        "keep_alive": "10m",
        "options": {
            "num_ctx": 4096,
            "num_predict": 256,
            "temperature": 0.2
        }
    }

    start_time = time.perf_counter()

    try:
        response = session.post(
            OLLAMA_URL,
            json=payload,
            timeout=(10, 300)
        )

        if not response.ok:
            logging.error(
                "Ollama HTTP %s: %s",
                response.status_code,
                response.text[:1500]
            )
            raise RuntimeError(
                f"Ollama HTTP {response.status_code}: "
                f"{response.text[:1000]}"
            )

        result = response.json()

        total_time = time.perf_counter() - start_time

        load_time = result.get("load_duration", 0) / 1e9
        prompt_time = result.get("prompt_eval_duration", 0) / 1e9
        generation_time = result.get("eval_duration", 0) / 1e9

        prompt_tokens = result.get("prompt_eval_count", 0)
        generated_tokens = result.get("eval_count", 0)

        print("\n========== QWEN PERFORMANCE ==========")
        print(f"Total HTTP time:       {total_time:.3f}s")
        print(f"Model loading:         {load_time:.3f}s")
        print(f"Prompt processing:     {prompt_time:.3f}s")
        print(f"Answer generation:     {generation_time:.3f}s")
        print(f"Prompt tokens:         {prompt_tokens}")
        print(f"Generated tokens:      {generated_tokens}")
        print(f"Done reason:           {result.get('done_reason')}")
        print("======================================\n")

        message = result.get("message") or {}
        answer = message.get("content") or ""

        if not answer.strip():
            raise RuntimeError(
                "Qwen returned empty final content. "
                f"Done reason: {result.get('done_reason')}"
            )

        return answer.strip()

    except requests.RequestException as error:
        logging.exception("Ollama connection failed")
        raise RuntimeError(
            f"Unable to communicate with Ollama: {error}"
        ) from error
