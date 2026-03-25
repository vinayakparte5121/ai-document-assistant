# 📄 AI Document Assistant (RAG App)

An interactive **Retrieval-Augmented Generation (RAG)** application that allows users to upload a PDF and ask questions based on its content.

Built using **Streamlit, LangChain, FAISS, and Ollama (local LLM)**.

---

## 🚀 Features

* 📂 Upload any PDF document
* ✂️ Automatic text chunking
* 🧠 Local embeddings using Ollama
* 🔍 Semantic search with FAISS
* 🤖 LLM-powered question answering
* 🔒 Fully local (no API key required)

---

## 🏗️ Architecture

1. **PDF Upload** → User uploads document
2. **Text Extraction** → Extract text using PyPDF
3. **Chunking** → Split into smaller chunks
4. **Embeddings** → Convert chunks into vectors
5. **Vector Store** → Store in FAISS
6. **Retriever + LLM** → Answer user queries

---

## 📂 Project Files

* `app.py` → Streamlit UI 
* `ingest.py` → PDF loading & chunking 
* `embeddings.py` → Embedding model setup 
* `vector_store.py` → FAISS vector store 
* `rag_pipeline.py` → RAG chain logic 
* `requirements.txt` → Dependencies 

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/vinayakparte5121/ai-document-assistant.git
cd ai-document-assistant
```

### 2. Create virtual environment

```bash
conda create -n rag_app python=3.10
conda activate rag_app
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

## 🤖 Setup Ollama (Required)

Install Ollama and pull required models:

```bash
ollama pull phi3:mini
ollama pull nomic-embed-text
```

Start Ollama:

```bash
ollama serve
```

---

## ▶️ Run the App

```bash
streamlit run app.py
```

Open in browser:

```
http://localhost:8501
```

---

## 💡 How It Works

* The uploaded PDF is converted into text
* Text is split into chunks of 500 characters
* Each chunk is embedded using `nomic-embed-text`
* Stored in FAISS vector database
* Top relevant chunks are retrieved
* Passed to `phi3:mini` LLM for answering

---

## 🛠️ Tech Stack

* Streamlit
* LangChain
* FAISS
* Ollama (Local LLM)
* PyPDF

---

## 📚 Key Learnings

- Built an end-to-end RAG pipeline from scratch
- Implemented semantic search using FAISS
- Worked with local LLMs via Ollama (no API dependency)
- Understood document chunking and embedding strategies
- Integrated backend pipeline with Streamlit UI

---

## 📌 Future Improvements

* Support multiple documents
* Add chat history
* Improve UI/UX
* Add source citations
* Deploy using Docker

---

## 🤝 Contributing

Feel free to fork and improve this project!

---

## 📜 License

This project is open-source and available under the MIT License.

## 👤 Author

**Vinayak Parte**

- GitHub: https://github.com/vinayakparte5121