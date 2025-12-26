import os
import requests
from dotenv import load_dotenv

load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

def generate_response(user_input, emotion):
    prompt = f"""
    The user feels {emotion}.
    Respond as an empathetic virtual assistant.
    Be supportive and understanding.

    User: {user_input}
    Assistant:
    """

    url = "https://api.groq.com/openai/v1/chat/completions"

    headers = {
        "Authorization": f"Bearer {GROQ_API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": "llama-3.1-8b-instant",
        "messages": [
            {"role": "system", "content": "You are an empathetic emotion-aware assistant."},
            {"role": "user", "content": prompt}
        ],
        "temperature": 0.7
    }

    response = requests.post(url, headers=headers, json=payload)
    data = response.json()

    if "choices" not in data:
        return f"Groq API Error: {data}"

    return data["choices"][0]["message"]["content"]
