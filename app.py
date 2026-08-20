import streamlit as st
from pdf_handler import extract_text
from ai import ask_ai

uploaded_file = st.file_uploader("Uplode your pdf",type=["pdf"])

if uploaded_file:
    text = extract_text(uploaded_file)
    st.success("PDF uploaded successfully!")

question = st.text_input("Ask a question about your PDF")

if uploaded_file and question:
    if st.button("Ask AI"):
        with st.spinner("Thinking.."):
            answer = ask_ai(text,question)

        st.subheader("🤖 AI Answer")
        st.write(answer)