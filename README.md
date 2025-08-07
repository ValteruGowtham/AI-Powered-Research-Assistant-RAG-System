# AI-Powered Research Assistant (RAG)

A full-stack Retrieval-Augmented Generation (RAG) assistant using LangChain, OpenAI, FAISS, and Streamlit.

## Features
- **Conversational QA** over your own documents (PDF, TXT, DOCX)
- **Streamlit frontend** for chat and document upload
- **FastAPI backend** for chat and indexing endpoints
- **Automatic document chunking and embedding**
- **Source attribution** for every answer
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
pip install fastapi uvicorn streamlit langchain langchain-community langchain-openai langchain-core langchain-text-splitters python-dotenv sentence-transformers faiss-cpu
```

### 3. Set Up Environment Variables
Create a `.env` file in the project root with your OpenAI API key:
```
OPENAI_API_KEY=sk-...
```

### 4. Start the Backend
```bash
python main.py
```
- Runs FastAPI at `http://localhost:8000`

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
- Ensure your `.env` file is present and correct.
- If you add new documents, use the upload endpoint or restart the backend to re-index.
- For CORS or connection issues, make sure both backend and frontend are running.

## Credits
- Built with [LangChain](https://python.langchain.com/), [OpenAI](https://platform.openai.com/), [FAISS](https://github.com/facebookresearch/faiss), and [Streamlit](https://streamlit.io/).
