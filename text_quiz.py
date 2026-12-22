import os
import json
import time
from dotenv import load_dotenv
from google import genai
from google.genai import types

print("Quiz banana shuru...")

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

MODEL = "gemini-3.5-flash-lite"

notes = """
Python mein loop ek kaam ko baar-baar chalane ke liye hota hai.
for loop tab use hota hai jab pata ho kitni baar chalana hai.
range(5) 0 se 4 tak 5 baar chalta hai.
while loop tab tak chalta hai jab tak condition sahi ho.
Loop mein condition kabhi galat na ho to wo kabhi nahi rukta, ise infinite loop kehte hain.
"""

prompt = f"""
Neeche diye notes se 5 MCQ sawal banao.
Har sawal ke liye ye cheezein do:
- topic: sawal kis bade concept ka hai. Poore quiz mein sirf 2-3 alag topic use karo, har sawal mein naya topic mat banao.
- question: sawal (simple Hinglish mein)
- options: exactly 4 options ki list. Sirf ek option sahi ho, baaki saaf galat ho.
- answer: sahi option, options mein se bilkul wahi text
- explain: sahi jawab kyun sahi hai (1 line)

Sirf JSON list wapas do, aur kuch nahi.

Notes:
{notes}
"""

response = None
for attempt in range(5):
    try:
        response = client.models.generate_content(
            model=MODEL,
            contents=prompt,
            config=types.GenerateContentConfig(response_mime_type="application/json"),
        )
        break
    except Exception as e:
        print(f"Koshish {attempt + 1} fail hui: {e}")
        time.sleep(15)

if response is None:
    print("AI abhi busy hai, thodi der baad try karo.")
    raise SystemExit

questions = json.loads(response.text)

for i, q in enumerate(questions):
    print(f"Sawal {i + 1}: {q['question']}")
    print("Options:", q["options"])
    print("Sahi jawab:", q["answer"])
    print("Topic:", q["topic"])
    print()