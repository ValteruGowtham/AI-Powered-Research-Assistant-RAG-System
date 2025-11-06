# AI-Powered Research Assistant (RAG)

A full-stack Retrieval-Augmented Generation (RAG) assistant using LangChain, OpenAI, FAISS, and Streamlit.

## Features
- **Conversational QA** over your own documents (PDF, TXT, DOCX)
- **Streamlit frontend** for chat and document upload
- **FastAPI backend** for chat and indexing endpoints
- **Automatic document chunking and embedding** with OpenAI
- **Source attribution** for every answer
- **Network-resilient** - Works behind firewalls/proxies
- **Easy extensibility** for new document types and models

## Project Structure
```
RAG proj/
│
├── main.py                  # FastAPI backend (serves /chat and /upload)
├── frontend/
│   └── app.py               # Streamlit frontend UI
├── QA/
│   └── rag_pipeline.py      # RAG pipeline logic (LangChain, FAISS, LLM, etc.)
├── loaders/
│   ├── all_loaders.py       # Aggregates all document loaders
│   ├── doc.py               # DOCX loader
│   ├── pdf.py               # PDF loader
│   ├── txt.py               # TXT loader
│   └── web.py               # Webpage loader (optional)
├── utils/
│   ├── embeddings.py        # Custom embedding generator (HuggingFace)
│   └── splitter.py          # Text splitter for chunking documents
├── vectorstore/
│   ├── faiss_store.py       # FAISS index management (custom, not always used)
│   ├── index.faiss          # FAISS index file (auto-generated)
│   └── index.pkl            # FAISS metadata (auto-generated)
└── data/
    └── uploads/             # Uploaded documents (created at runtime)
```

## Setup

### 1. Clone the Repository
```bash
git clone <your-repo-url>
cd "RAG proj"
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
# If requirements.txt is missing, install manually:
pip install fastapi uvicorn[standard] python-multipart streamlit langchain langchain-community langchain-openai langchain-classic langchain-core langchain-text-splitters python-dotenv sentence-transformers faiss-cpu requests unstructured python-docx pypdf tiktoken
```

### 3. Set Up Environment Variables
Create a `.env` file in the project root with your OpenAI API key:
```
OPENAI_API_KEY=sk-...
```

### 4. Start the Backend
```bash
# Windows PowerShell
& "path/to/python.exe" -m uvicorn main:app --host 127.0.0.1 --port 8001

# Or use the virtual environment
& ".venv/Scripts/python.exe" -m uvicorn main:app --host 127.0.0.1 --port 8001
```
- Runs FastAPI at `http://localhost:8001`
- Note: Port 8001 is used to avoid conflicts with other services

### 5. Start the Frontend
```bash
streamlit run frontend/app.py
```
- Opens the Streamlit UI in your browser.

## Usage
1. **Upload documents** using the Streamlit UI.
2. **Ask questions** in the chat box.
3. **View answers and sources** in the conversation history.

## Adding Documents
- Place files in `data/uploads/` or use the upload button in the UI.
- Supported formats: PDF, TXT, DOCX.

## Customization
- **Embeddings**: Switch between OpenAI and HuggingFace in `QA/rag_pipeline.py`.
- **Chunking**: Adjust chunk size/overlap in `utils/splitter.py`.
- **Document types**: Add more loaders in `loaders/all_loaders.py`.

## Troubleshooting

### Network/Firewall Issues with Embeddings
If you encounter errors like `Failed to resolve 'openaipublic.blob.core.windows.net'`:
- This has been fixed by setting `chunk_size=1` in `OpenAIEmbeddings` initialization
- The system now bypasses the tiktoken download requirement
- Embeddings still work correctly via OpenAI's API

### Common Issues
- Ensure your `.env` file is present and correct.
- If you add new documents, use the upload endpoint or restart the backend to re-index.
- For CORS or connection issues, make sure both backend and frontend are running.
- If port 8001 is in use, change the port in both `main.py` startup and `frontend/app.py` API URLs.

### Import Compatibility
- Uses `langchain-classic` for ConversationalRetrievalChain and ConversationBufferMemory
- Uses `langchain-openai` for ChatOpenAI and OpenAIEmbeddings
- Compatible with LangChain v1.x

## Credits
- Built with [LangChain](https://python.langchain.com/), [OpenAI](https://platform.openai.com/), [FAISS](https://github.com/facebookresearch/faiss), and [Streamlit](https://streamlit.io/).
