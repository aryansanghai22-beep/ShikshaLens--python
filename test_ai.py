import os
from dotenv import load_dotenv
from google import genai

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

MODEL = "gemini-3.5-flash-lite"

client = genai.Client(api_key=api_key)

response = client.models.generate_content(
    model=MODEL,
    contents="Python mein list kya hoti hai? 2 line mein simple Hindi mein batao.",
)

print(response.text)