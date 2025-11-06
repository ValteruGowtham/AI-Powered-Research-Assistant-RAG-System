# main.py
from fastapi import FastAPI, UploadFile, File, HTTPException
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
import os
import shutil
import sys

# Project setup
sys.path.append(os.path.abspath('.'))
from QA.rag_pipeline import ConversationalRAG

# Load environment variables
load_dotenv()
openai_key = os.getenv("OPENAI_API_KEY")
if not openai_key:
    raise EnvironmentError("OPENAI_API_KEY not found in .env")

# FastAPI app setup
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # For development only
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Models
class ChatRequest(BaseModel):
    question: str

class ChatResponse(BaseModel):
    answer: str
    sources: list[str]

# Directories
UPLOAD_DIR = "./data/uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

# Initialize the RAG system
rag_chat = ConversationalRAG()

# --- Upload Endpoint ---
@app.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    file_path = os.path.join(UPLOAD_DIR, file.filename)

    with open(file_path, "wb") as f:
        shutil.copyfileobj(file.file, f)

    # ✅ Rebuild index after upload
    try:
        rag_chat.rebuild_index()
        return {"filename": file.filename, "status": "uploaded and indexed"}
    except Exception as e:
        # Surface a proper error code so the frontend can alert accurately
        raise HTTPException(status_code=500, detail=f"indexing failed: {e}")


# --- Chat Endpoint ---
@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    try:
        result = rag_chat.ask(request.question)
        answer = result["answer"]
        sources = result["source_documents"]

        return ChatResponse(
            answer=answer,
            sources=[doc.page_content[:300] for doc in sources]
        )
    except Exception as e:
        return ChatResponse(answer=f"Error: {str(e)}", sources=[])
