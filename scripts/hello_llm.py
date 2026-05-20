import os
from dotenv import load_dotenv
from groq import Groq

# Load environment variables from .env file
load_dotenv()

api_key = os.getenv("GROQ_API_KEY")
if not api_key:
    raise ValueError("GROQ_API_KEY is not set in the environment variables.")

# Initialize Groq client
client = Groq(api_key=api_key)

# Make a simple request to the LLM
response = client.chat.completions.create(
    model='llama-3.3-70b-versatile',
    messages=[
        {"role": "system", "content": "You are a concise GenAI mentor."},
        {"role": "user", "content": "In one sentence, what is a token in LLMs?"},
    ],
    temperature=0.2,
    max_tokens=100,
)

# Extract and print the reply
reply = response.choices[0].message.content
print("\n=== LLM REPLY ===")
print(reply)
print("\n=== METADATA ===")
print(f"Model used   : {response.model}")
print(f"Prompt tokens: {response.usage.prompt_tokens}")
print(f"Reply tokens : {response.usage.completion_tokens}")
print(f"Total tokens : {response.usage.total_tokens}")