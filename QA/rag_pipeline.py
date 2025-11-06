import os
from dotenv import load_dotenv
from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings
from langchain_openai import ChatOpenAI
from langchain_classic.chains import ConversationalRetrievalChain
from langchain_classic.memory import ConversationBufferMemory

from loaders.all_loaders import custom_loader
from utils.splitter import split_text as custom_text_splitter

# Load API key from .env file
load_dotenv()

class ConversationalRAG:
    def __init__(self):
        openai_key = os.getenv("OPENAI_API_KEY")
        if not openai_key:
            raise ValueError("OPENAI_API_KEY not found in .env file")

        # Use chunk_size=1 to bypass tiktoken requirement (fixes network/firewall issues)
        self.embedding = OpenAIEmbeddings(chunk_size=1)
        self.llm = ChatOpenAI(temperature=0.5, model="gpt-3.5-turbo")
        self.memory = ConversationBufferMemory(memory_key="chat_history", return_messages=True, output_key="answer")

        index_path = "vectorstore/index.faiss"
        if os.path.exists(index_path):
            print("🔄 Loading existing FAISS index...")
            self.db = FAISS.load_local("vectorstore", self.embedding, allow_dangerous_deserialization=True)
        else:
            print("⚙️ No index found, creating new one...")
            self._build_index()

        self._create_qa_chain()

    def _create_qa_chain(self):
        self.qa_chain = ConversationalRetrievalChain.from_llm(
            llm=self.llm,
            retriever=self.db.as_retriever(),
            memory=self.memory,
            return_source_documents=True,
            output_key="answer"
        )

    def _build_index(self):
        documents = custom_loader("data/")
        split_docs = custom_text_splitter(documents)
        split_docs = [doc for doc in split_docs if doc.page_content.strip()]
        self.db = FAISS.from_documents(split_docs, self.embedding)
        self.db.save_local("vectorstore")

    def rebuild_index(self):
        print("♻️ Rebuilding FAISS index...")
        self._build_index()
        self.memory.clear()  # 🧠 Clear old conversation context
        self._create_qa_chain()
        print("✅ Index rebuilt and memory cleared.")

    def ask(self, question: str):
        return self.qa_chain.invoke({"question": question})
