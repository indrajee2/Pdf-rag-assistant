import os,uuid,io
import fitz
import pytesseract
from PIL import Image
from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.responses import JSONResponse
from embedding import document_embedding
from schemas import Query
from groq_model import chat_bot

app = FastAPI() 
BASE_DIR="user_pdf"

TESSERACT_PATH = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

# Check if path exists
if os.path.exists(TESSERACT_PATH):
    pytesseract.pytesseract.tesseract_cmd = TESSERACT_PATH
 

@app.post("/upload-pdf/")
async def extract_text_from_pdf(pdf_file: UploadFile = File(...)):
    """ The api allow user to upload their pdf 
        1. when user upload the pdf this function generate the randon id as session id
        2. check the file type is pdf or not .
        3. if the file is pdf extract the all text fron the pdf.
            1. if image in the pdf then this function also extract the text from the image.
        4. pass the extracted data to the embedding module.
        5. embedding module embedded the text send the message to this function like vector store."""
    # session_id=str(uuid.uuid4())[:5]
    if pdf_file.content_type != "application/pdf":
        raise HTTPException(status_code=400, detail="Only PDF files are allowed.")
    try:
        pdf_bytes = await pdf_file.read()
        doc = fitz.open(stream=pdf_bytes, filetype="pdf")
        extracted_text = ""

        for page_num in range(doc.page_count):
            page=doc.load_page(page_num)
            page_content=page.get_text()
            # print(page_image)
            image_pix=page.get_pixmap()
            img=Image.open(io.BytesIO(image_pix.tobytes('png')))
            tesseract_text=pytesseract.image_to_string(img)  #store the image text
            # print(img)
            # print("page content",page_content,"-----------------")
            # print("teseract data -----",tesseract_text)
            page_content += tesseract_text
            extracted_text +=page_content
        
        vector_success=document_embedding(extracted_text)
        return {"filename": pdf_file.filename,
                "message":vector_success}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing PDF: {e}")


@app.post("/query/")
async def ask_query(user:Query):
    """this api  takes the user query and send to embedding module for similarity check.
    if matched then send to the llm modal to generate the friendly answer."""
    query=user.ask_query
    # user_path = os.path.join(BASE_DIR,)
    # if not os.path.exists(user_path):
    #     return JSONResponse({"Error":"Upload your pdf first."})
    # docs=similar_document(query,session_id)
    # text_content=""
    # for i in docs:
    #     text_content +=i.page_content
    
    result=chat_bot(query)

    return JSONResponse({"result":result})




