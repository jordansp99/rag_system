import os

from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq()

completion = client.chat.completions.create(
    model="qwen/qwen3-32b",
    messages=[{"role": "user", "content": "tell me a story"}],
)

print(completion.choices[0].message.content)
