from ollama import chat


MODEL_NAME = "analis-pasar-12b"


def analyze_with_gemma(prompt: str) -> str:

    response = chat(
        model=MODEL_NAME,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response["message"]["content"]