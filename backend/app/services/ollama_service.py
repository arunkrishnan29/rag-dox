
import ollama

# Ollama local server configuration
OLLAMA_HOST = "http://localhost:11434"

# Model configuration
MODEL_NAME = "qwen2.5:7b"

# Create Ollama client
client = ollama.Client(host=OLLAMA_HOST)


def check_connection():
    """
    Check whether Ollama is running
    and our required model is available.
    """
    try:
        response = client.list()

        available_models = [
            model.model for model in response.models
        ]

        if MODEL_NAME not in available_models:
            return False, f"Model {MODEL_NAME} not found."

        return True, "Ollama connected successfully."

    except Exception as error:
        return False, f"Ollama connection failed: {error}"


def generate_response(prompt, system_prompt=None):
    """
    Send a prompt to Qwen2.5 and return its response.
    """

    messages = []

    if system_prompt:
        messages.append({
            "role": "system",
            "content": system_prompt
        })

    messages.append({
        "role": "user",
        "content": prompt
    })

    try:
        response = client.chat(
            model=MODEL_NAME,
            messages=messages
        )

        return response.message.content

    except Exception as error:
        raise RuntimeError(
            f"Failed to generate response: {error}"
        ) from error
