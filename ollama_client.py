"""Shared client for the local Ollama chat API."""

import requests

OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL = "llama3.2:3b"
REQUEST_TIMEOUT = (5, 180)  # Connection and read timeouts, in seconds.


class OllamaError(RuntimeError):
    """Raised when Ollama cannot provide a valid chat response."""


def get_ai_response(messages):
    """Send conversation history to Ollama and return the assistant's reply."""
    try:
        response = requests.post(
            OLLAMA_URL,
            json={"model": MODEL, "messages": messages, "stream": False},
            timeout=REQUEST_TIMEOUT,
        )
        response.raise_for_status()
    except requests.exceptions.Timeout as exc:
        raise OllamaError("Ollama took too long to respond. Please try again.") from exc
    except requests.exceptions.ConnectionError as exc:
        raise OllamaError(
            "Could not connect to Ollama. Open Ollama or run 'ollama serve'."
        ) from exc
    except requests.exceptions.HTTPError as exc:
        status = exc.response.status_code if exc.response is not None else None
        if status == 404:
            raise OllamaError(
                f"Model or endpoint not found. Run 'ollama pull {MODEL}' and try again."
            ) from exc
        raise OllamaError(f"Ollama returned an HTTP error ({status}).") from exc
    except requests.exceptions.RequestException as exc:
        raise OllamaError("Could not complete the request to Ollama.") from exc

    try:
        answer = response.json()["message"]["content"]
    except (ValueError, KeyError, TypeError) as exc:
        raise OllamaError("Ollama returned an unexpected response.") from exc

    if not isinstance(answer, str) or not answer.strip():
        raise OllamaError("Ollama returned an empty or invalid reply.")
    return answer
