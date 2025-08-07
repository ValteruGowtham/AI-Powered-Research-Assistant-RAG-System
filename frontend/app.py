import streamlit as st
import requests

st.set_page_config(page_title="AI Research Assistant", layout="wide")

st.title("📚 AI-Powered Research Assistant")
st.markdown("Ask questions about your documents or websites. Powered by RAG + LangChain + OpenAI 3.5")

# Backend endpoints
API_CHAT_URL = "http://localhost:8000/chat"
API_UPLOAD_URL = "http://localhost:8000/upload"

# Initialize session history
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# Upload documents
uploaded_files = st.file_uploader(
    "📤 Upload files (PDF, DOCX, or TXT)",
    type=["pdf", "docx", "txt"],
    accept_multiple_files=True
)

if uploaded_files:
    for file in uploaded_files:
        with st.spinner(f"Uploading and indexing {file.name}..."):
            try:
                response = requests.post(
                    API_UPLOAD_URL,
                    files={"file": (file.name, file, file.type)}
                )
                if response.status_code == 200:
                    st.success(f"✅ {file.name} uploaded and indexed successfully!")
                else:
                    st.warning(f"⚠️ Upload succeeded but indexing may have failed.")
            except Exception as e:
                st.error(f"❌ Upload failed: {e}")

# Ask question
question = st.text_input("💬 Ask a question:")

if st.button("Ask") and question.strip():
    try:
        response = requests.post(API_CHAT_URL, json={"question": question})
        result = response.json()

        # Only save if there's a valid response
        if "answer" in result and result["answer"].strip():
            st.session_state.chat_history.append(
                (question, result["answer"], result.get("sources", []))
            )
        else:
            st.warning("⚠️ No valid answer returned.")
    except Exception as e:
        st.error(f"❌ Error: {str(e)}")

# Show chat history
st.divider()
st.subheader("🧠 Conversation History")

for q, a, sources in reversed(st.session_state.chat_history):
    st.markdown(f"**Q:** {q}")
    st.markdown(f"**A:** {a}")
    if sources:
        with st.expander("📄 Sources"):
            for s in sources:
                st.code(s[:500], language="text")
    st.markdown("---")

# Clear history
if st.button("🔄 Clear Chat"):
    st.session_state.chat_history = []
    st.experimental_rerun()
