import streamlit as st

st.title("ShikshaLens")
st.write("Apna AI study companion")

name = st.text_input("tumhara naam")

if st.button("Shuru karo"):
    st.success(f"Namaste {name}, chalo padhai shuru karte hain!")