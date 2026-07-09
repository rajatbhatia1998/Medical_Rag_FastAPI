from langchain_groq import ChatGroq
from dotenv import load_dotenv
load_dotenv()
from langchain_core.prompts import PromptTemplate
import os
import getpass




def get_llm():
    llm = ChatGroq(model="llama-3.1-8b-instant")
    
    return llm



