import streamlit as st

st.title("ShikshaLens Quiz")

questions = [
    {
        "topic": "Print aur Input",
        "question": "Python mein screen par dikhane wala function?",
        "options": ["input", "print", "int", "len"],
        "answer": "print",
        "explain": "print() screen par kuch dikhata hai. input() user se kuch leta hai.",
    },
    {
        "topic": "List",
        "question": "List ki counting kahan se shuru hoti hai?",
        "options": ["0", "1", "2", "-1"],
        "answer": "0",
        "explain": "Python mein pehla item index 0 par hota hai, 1 par nahi.",
    },
    {
        "topic": "Data types",
        "question": "Text ko number mein badalne wala function?",
        "options": ["str", "int", "print", "range"],
        "answer": "int",
        "explain": "int('5') text '5' ko number 5 bana deta hai. str() ulta karta hai.",
    },
]

for i, q in enumerate(questions):
    st.radio(q["question"], q["options"], index=None, key=f"q{i}")

if st.button("Submit"):
    score = 0
    weak = {}

    for i, q in enumerate(questions):
        user_answer = st.session_state[f"q{i}"]
        if user_answer == q["answer"]:
            score = score + 1
        else:
            weak[q["topic"]] = weak.get(q["topic"], 0) + 1
            st.error(f"Sawal {i + 1} galat. Sahi jawab: {q['answer']}")
            st.info(q["explain"])

    st.subheader(f"Tumhara score: {score} / {len(questions)}")

    if len(weak) == 0:
        st.success("Shabaash! Koi weak topic nahi.")
    else:
        st.warning("Ye topics dobara padho:")
        for topic in weak:
            st.write(f"- {topic} (galat: {weak[topic]})")