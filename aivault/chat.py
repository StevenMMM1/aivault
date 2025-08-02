import os
import openai

openai.api_key = os.getenv("OPENAI_API_KEY")

def chat_with_note(note, question):
    prompt = f"Context:
{note}

Question: {question}
Answer:"
    response = openai.ChatCompletion.create(
        model="gpt-4",
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content.strip()
