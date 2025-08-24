
# PDF Chatbot
Welcome to the PDF Chatbot! This application allows users to upload PDF documents and interact with the content by asking questions. The chatbot utilizes natural language processing to provide relevant answers based on the text extracted from the uploaded PDF.

## Features

- **PDF Upload**: Users can easily upload their PDF files.
- **Question Answering**: Ask questions related to the content of the PDF, and receive accurate responses.
- **User-Friendly Interface**: Simple and intuitive design for seamless interaction.
- **Multi-Language Support**: Supports multiple languages for a wider audience hindi and engish.

## Requirements

To run this application, you will need:

- Python 3.10 +
- Required Python packages (listed in `requirements.txt`)

## Create Virtualenv

1. pip install virtualenv
2. python -m venv myenv


## ⚙️ Installation
1. Clone the repo:
   ```bash
   https://github.com/indrajee2/Pdf-rag-assistant.git
   cd Chatbot
   ```

## Installation

1. pip install -r requirements.txt

## Guidance
1. Go inside the CHATBOT file
2. uvicorn main:app --reload

## Visit
http://127.0.0.1:8000/docs    #for all api endpoints

http://127.0.0.1:8000/docs#/default/extract_text_from_pdf_Upload_pdf__post       #for upload pdf endpoint

http://127.0.0.1:8000/docs#/default/ask_query_query__post      #for question and answering endpoint


## 📌 Future Improvements
- ✅ Add UI (Streamlit/React frontend) for user-friendly PDF upload and chat.
- ✅ Support multiple PDF files at once.
- ✅ Enhance memory for multi-turn conversations.
>>>>>>> 3c63452 (pdf chatbot)
