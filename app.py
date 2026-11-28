import streamlit as st
import httpx2
from google.genai import errors
from book_assistant import ask_gemini, find_matching_sentences

st.title("Book Q&A")
st.caption("Upload a .txt file, then ask questions about its contents.")

uploaded_file = st.file_uploader("Upload a short .txt file", type=["txt"])

if uploaded_file is None:
    st.info("Upload a .txt file to begin.")
    st.stop()

book_text = uploaded_file.getvalue().decode("utf-8").strip()

st.caption(f"Loaded {len(book_text)} characters from book.txt")

question = st.text_input("Ask a question")

if st.button("Ask"):
    if not question.strip():
        st.warning("Enter a question first.")
    else:
        try:
            with st.spinner("Asking Gemini..."):
                answer, elapsed_seconds = ask_gemini(book_text, question)

            st.write(answer)
            st.caption(f"Response time: {elapsed_seconds:.2f} seconds")

        except (httpx2.TimeoutException, errors.APIError) as error:
            print("Gemini request failed:", error)
            st.error("Gemini is temporarily unavailable. Try again later.")
st.divider()
st.subheader("Offline keyword search")

with st.form("local_search_form"):
    keyword = st.text_input("Search the book by keyword")
    search_submitted = st.form_submit_button("Search locally")

if search_submitted:
    matches = find_matching_sentences(book_text, keyword)

    if matches:
        for sentence in matches:
            st.write("-", sentence + ".")
    else:
        st.info("No matching sentence found.")