import os
import shutil
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_core.documents import Document
from langchain_community.vectorstores import FAISS
from langchain_text_splitters import RecursiveCharacterTextSplitter

embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-mpnet-base-v2")

BASE_DIR="user_pdf"
os.makedirs(BASE_DIR,exist_ok=True)

def document_embedding(document):
    # print(document)
    """ this function create the document object for the text and then chunk the document object
    using recursiveCharacterTextSpliter then  store the chunked data to the vector database (FAISS)
    then create the unique address to store the vactor data."""
    docs=[Document(page_content=document)]
    # print(docs)
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=100)
    all_splits = text_splitter.split_documents(docs)
    # print(all_splits)
    vector_store=FAISS.from_documents(all_splits,embeddings)
    file_path=os.path.join(BASE_DIR,"PDF")
    if os.path.exists(file_path):
        shutil.rmtree(file_path)
        vector_store.save_local(file_path)
    vector_store.save_local(file_path)
    return "pdf uploaded successfully"


def retriever_func():
    """this function takes the user query and session id to match 
    the address of pdf content .
    and search the similar result from the vector database"""
    
    vactor_db=FAISS.load_local(f"user_pdf/PDF",embeddings,allow_dangerous_deserialization=True)
    if not vactor_db:
        return f"Something went wrong"
    
    return vactor_db.as_retriever(search_kwargs={"k":3})
