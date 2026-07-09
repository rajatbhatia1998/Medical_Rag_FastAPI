from fastapi import FastAPI , File, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from middlewares.exception_handler import catch_exception_middleware
from modules.data_models import QuestionRequest
from modules.search_pdf_agent import search_agent
from modules.pdf_loaders import handleSplitting
app = FastAPI(title="Medical Assitant API",description="API for AI medical assistant QnA chatbot")

#CORS MIDDLEWARE SETUP

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

#exception middleware setup
app.middleware("http")(catch_exception_middleware)




@app.get('/')
async def root():
    return {"message":"App is up"}


@app.post('/question')
async def question_route(question:QuestionRequest):
    
    res = search_agent.invoke({"messages":[{"role":"user","content":question.question}]},{"configurable":{"thread_id":"98777"}})
    return {"question":question,"answer":res["messages"][-1].content,"data":res}
   


@app.post('/upload_doc')
async def upload_doc_route(file:UploadFile = File(...)):
    #validate file extension handeling
    if not file.filename.endswith('pdf'):
        raise HTTPException(status_code=400,detail="Invalid uploaded file type , Only PDF allowed")
    
    res = await handleSplitting(file)

    #file_data  = await file.read()
    if(res["status"] == True):
        return {
            "status":True,
            "file_name":file.filename,
            "content_type":file.content_type,
            "message":"Document Loaded , You can start with your conversation !"
        }
   
    


