import requests

OLLAMA_URL = "http://192.168.252.1:11434/api/generate"
MODEL_NAME = "llama3.2:1b"


def ask_ollama(question: str) -> str:
    try:
        response = requests.post(
            OLLAMA_URL,
            json={
                "model": MODEL_NAME,
                "prompt": question,
                "stream": False
            },
            timeout=120
        )

        response.raise_for_status()
        result = response.json()

        return result.get("response", "No response received.")

    except requests.exceptions.ConnectionError:
        return "Error: Ollama is not reachable. Please check Ollama."

    except requests.exceptions.Timeout:
        return "Error: The AI model took too long to respond."

    except requests.exceptions.RequestException as error:
        return f"Error communicating with Ollama: {error}"
