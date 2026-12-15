
import requests


OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "qwen2.5:latest"


def ask_ollama(question, data_context):

    prompt = f"""
You are an expert AI Data Analyst.

Analyze the following dataset information:

{data_context}

Answer the user's question using the available information.

Use the dataset information and VERIFIED PYTHON CALCULATIONS provided above. These calculations always relate to the currently uploaded dataset. Never rely on product names or statistics from previous datasets.

IMPORTANT RULES:
1. Use VERIFIED PYTHON CALCULATIONS when available.
2. Never invent numbers, product names, or statistics.
3. If information is missing, clearly say so.
4. Explain calculations in simple language.
5. Do not confuse stock quantity with stock value.

User question:
{question}
"""

    try:
        response = requests.post(
            OLLAMA_URL,
            json={
                "model": MODEL_NAME,
                "prompt": prompt,
                "stream": False
            },
            timeout=300
        )

        response.raise_for_status()

        return response.json()["response"]

    except requests.exceptions.RequestException as error:
        return f"Error connecting to Ollama: {error}"

