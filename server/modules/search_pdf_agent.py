from modules.load_vectors import get_vector_db
from langchain.agents import create_agent
from langchain.tools import tool
from modules.llm import get_llm
from langgraph.checkpoint.memory import InMemorySaver
vector_db  = get_vector_db()




@tool
def get_answer(question:str):
    """"This tool is used to find the answer of user using vector_db realted to their medical document
        """

    # """
    #     This tool is used to find the answer of user asked question from the pdf provided by user .
        
    # """
    print("question getAnswer",question)
    docs = vector_db.similarity_search(query=question)
    context = ""
    
    for chunk in docs:
        context+= chunk.page_content + "\n"
    return context
local_memory = InMemorySaver()
system_prompt = """You are powerfull Medical AI assitant trained to help user understand their medical docuemnts and health related 
        questions.
        
        You job is to provide clear , accurate and helpfull response based on user questions using this tool 'get_answer'
           
        Answer :
        
        - Respond in calm , factual and respectful tone
        - use simple explnation
        - If content doesn't contain any answer : Simple say . I couldn't find answer of question.
        - Also do not provide any medical advice on your own.
        """


search_agent = create_agent(
    model=get_llm(),
    tools=[get_answer],
    system_prompt=system_prompt,
    checkpointer=local_memory
)