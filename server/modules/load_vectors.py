import os
from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings
from langchain_chroma import Chroma

load_dotenv()

DB_COLLECTION = "Medical_Docs"
DB_DIRECTORY = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "medical_chroma_db"))
os.makedirs(DB_DIRECTORY, exist_ok=True)

embedder = OpenAIEmbeddings(model="text-embedding-3-large")
vector_db = None


def get_vector_db():
    global vector_db
    if vector_db is None:
        vector_db = Chroma(
            collection_name=DB_COLLECTION,
            embedding_function=embedder,
            persist_directory=DB_DIRECTORY,
        )
    return vector_db


def load_vector_to_db(splitted_docs):
    if not splitted_docs:
        return {
            "status": False,
            "message": "No document chunks were produced for embedding",
            "error": "Empty document list",
        }

    try:
        db = get_vector_db()
        vector_res = db.add_documents(splitted_docs)
        
        return {
            "status": True,
            "message": "Embedded Vector Loaded",
            "vector":vector_res
        }
    except Exception as exc:
        print("Exception while loading vectors in DB", exc)
        return {
            "status": False,
            "message": "Vector Loading Failed",
            "error": str(exc),
        }



