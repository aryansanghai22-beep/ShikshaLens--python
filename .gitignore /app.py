import streamlit as st

st.title("ShikshaLens")
st.write("Apna AI study companion")

name = st.text_input("aryan")

if st.button("Shuru karo"):
    st.success(f"Namaste {aryan}, chalo padhai shuru karte hain!")