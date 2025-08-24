import streamlit as st
import requests
import io

# Your FastAPI backend URL
API_URL = "http://127.0.0.1:8000"

st.set_page_config(page_title="PDF Chatbot", layout="centered")

st.title("📚 PDF Chatbot with RAG")



st.header("Upload a PDF")
uploaded_file = st.file_uploader("Choose a PDF file", type=["pdf"])

if uploaded_file is not None:
    if st.button("Upload"):
        # Convert BytesIO to file-like object
        file_bytes = io.BytesIO(uploaded_file.getvalue())

        # Proper file format for requests
        files = {"pdf_file": (uploaded_file.name, file_bytes, "application/pdf")}

        response = requests.post(f"{API_URL}/upload-pdf/", files=files)

        if response.status_code == 200:
            st.success(response.json()["message"])
        else:
            st.error(f"Failed to upload PDF: {response.text}")



st.header(" Ask Questions about your PDF")

query = st.text_input("Enter your question:")

if st.button("Ask Question"):
    if query.strip():
        response = requests.post(f"{API_URL}/query/", json={"ask_query": query})
        if response.status_code == 200:
            st.subheader("Answer:")
            st.write(response.json()["result"])
        else:
            st.error("Failed to get answer")
    else:
        st.warning("Please enter a question.")

