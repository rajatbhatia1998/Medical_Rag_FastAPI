from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from modules.load_vectors import load_vector_to_db
from fastapi import File , UploadFile
from pathlib import Path

UPLOAD_DIR = Path("././knowledge_base/")
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)



async def handleSplitting(file:UploadFile = File(...)):
   local_file_path = UPLOAD_DIR / file.filename
   
   print(local_file_path)
   
   try:
        with open(local_file_path, "wb") as buffer:
            while content := await file.read(1024 * 1024):  # Read in 1MB chunks
                buffer.write(content)
                
        loader = PyPDFLoader(str(local_file_path))
        local_doc = loader.load()
        
        splitter = RecursiveCharacterTextSplitter(chunk_size=1000,chunk_overlap=300,separators=["\n\n", "\n", " ", ""])
        final_chunks = splitter.split_documents(local_doc)
        return load_vector_to_db(final_chunks)
   except Exception as exc:
        return {
           "error":exc,
           "status":False,
           "module":"pdf_loader"
        }
   
   
    