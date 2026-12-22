import os
import json
import time
import pandas as pd
import streamlit as st
from dotenv import load_dotenv
from google import genai
from google.genai import types
from pypdf import PdfReader

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

MODEL = "gemini-3.5-flash-lite"
PROGRESS_FILE = "progress.json"


def load_progress():
    try:
        with open(PROGRESS_FILE, "r") as f:
            return json.load(f)
    except Exception:
        return {}


def save_progress(progress):
    with open(PROGRESS_FILE, "w") as f:
        json.dump(progress, f)


def read_pdf(file):
    reader = PdfReader(file)
    text = ""
    for page in reader.pages[:10]:
        text = text + (page.extract_text() or "") + "\n"
    return text


def make_quiz(notes):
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
    for attempt in range(4):
        try:
            response = client.models.generate_content(
                model=MODEL,
                contents=prompt,
                config=types.GenerateContentConfig(response_mime_type="application/json"),
            )
            return json.loads(response.text)
        except Exception as e:
            print(f"Koshish {attempt + 1} fail hui: {e}")
            time.sleep(10)
    return None


st.title("ShikshaLens")
st.write("Apne notes paste karo ya PDF upload karo, quiz khud ban jaayega.")

notes = st.text_area("Apne notes yaha paste karo", height=200)
uploaded = st.file_uploader("Ya PDF upload karo", type="pdf")

if st.button("Quiz banao"):
    final_notes = notes

    if final_notes.strip() == "" and uploaded is not None:
        final_notes = read_pdf(uploaded)
        if final_notes.strip() == "":
            st.warning("Is PDF se text nahi nikla. Shayad ye scanned PDF hai.")

    if final_notes.strip() == "":
        st.warning("Pehle notes paste karo ya PDF upload karo.")
    else:
        final_notes = final_notes[:8000]
        with st.spinner("Quiz ban raha hai..."):
            quiz = make_quiz(final_notes)
        if quiz is None:
            st.error("AI abhi busy hai, thodi der baad try karo.")
        else:
            for key in list(st.session_state.keys()):
                if key.startswith("ans_"):
                    del st.session_state[key]
            st.session_state["quiz"] = quiz
            st.session_state["saved"] = False

if "quiz" in st.session_state:
    questions = st.session_state["quiz"]

    st.subheader("Quiz")
    for i, q in enumerate(questions):
        st.radio(q["question"], q["options"], index=None, key=f"ans_{i}")

    if st.button("Submit"):
        score = 0
        weak = {}
        progress = load_progress()

        for i, q in enumerate(questions):
            user_answer = st.session_state[f"ans_{i}"]
            topic = q["topic"]
            if topic not in progress:
                progress[topic] = {"right": 0, "wrong": 0}

            if user_answer == q["answer"]:
                score = score + 1
                progress[topic]["right"] = progress[topic]["right"] + 1
            else:
                progress[topic]["wrong"] = progress[topic]["wrong"] + 1
                weak[topic] = weak.get(topic, 0) + 1
                st.error(f"Sawal {i + 1} galat. Sahi jawab: {q['answer']}")
                st.info(q["explain"])

        if not st.session_state.get("saved", False):
            save_progress(progress)
            st.session_state["saved"] = True

        st.subheader(f"Tumhara score: {score} / {len(questions)}")

        if len(weak) == 0:
            st.success("Shabaash! Koi weak topic nahi.")
        else:
            st.warning("Ye topics dobara padho:")
            for topic in weak:
                st.write(f"- {topic} (galat: {weak[topic]})")

progress = load_progress()
if len(progress) > 0:
    st.subheader("Tumhari progress")
    data = {
        "Sahi": {t: v["right"] for t, v in progress.items()},
        "Galat": {t: v["wrong"] for t, v in progress.items()},
    }
    st.bar_chart(pd.DataFrame(data))