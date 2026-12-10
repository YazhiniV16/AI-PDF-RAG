
import ollama


def generate_answer(question, context):
    """
    Generate an answer using the Ollama LLM.
    """

    prompt = f"""
    You are a helpful AI assistant.

    Answer the user's question using only the
    information provided in the context.

    If the answer is not available in the context,
    say that you don't know based on the provided document.

    Context:
    {context}

    Question:
    {question}

    Answer:
    """

    response = ollama.chat(
        model="qwen2.5:3b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response["message"]["content"]
