# Retrieval-Augmented Generation (RAG) Demo  
**LlamaIndex + Chroma Vector DB + Groq (Llama-3 70B / Mixtral)**


![Python](https://img.shields.io/badge/Python-3.10%2B-blue)  
![License](https://img.shields.io/badge/License-MIT-green)

A fully functional, production-pattern **Retrieval-Augmented Generation** system built in pure Python.  
Indexes research papers and long-form essays, stores them in a vector database, and answers questions with source citations using state-of-the-art open-source / Groq-hosted LLMs.

## Why this project exists
- RAG is the #1 most in-demand practical AI skill in 2025  
- Demonstrates end-to-end understanding: ingestion → chunking → embeddings → vector storage → retrieval → generation  
- Zero-cost, fully local-first (except the LLM which runs on Groq’s free tier)

## Features
- **LlamaIndex** for document loading, chunking, and high-level RAG abstractions  
- **Chroma** vector database (persistent, lightweight, metadata-aware)  
- **BGE-small-en-v1.5** embeddings (top open-source model, runs on CPU)  
- **Groq** inference – 500+ tokens/sec with Llama-3–70B or Mixtral-8x22B (free tier)  
- Source citation with relevance scores  
- Beautiful **Streamlit** chat interface  
- One-click re-indexing (`get_or_create_collection` pattern)

## Tech Stack
| Layer               | Technology                                      |
|---------------------|-------------------------------------------------|
| Framework           | LlamaIndex (latest)                             |
| Vector DB           | Chroma (persistent)                             |
| Embeddings          | `BAAI/bge-small-en-v1.5` (HuggingFace)          |
| LLM                 | Groq → Llama-3–70B / Mixtral-8x22B              |
| UI                  | Streamlit                                       |

## Quick Start (5 minutes)

```bash
# 1. Clone and enter
git clone https://github.com/dpensky/rag-llamaindex-chroma.git
cd rag-llamaindex-chroma

# 2. Set up environment
python -m venv venv
source venv/bin/activate    # Windows: venv\Scripts\activate
pip install -r requirements.txt

# 3. Add your Groq API key
cp .env-example .env
# → paste your key from https://console.groq.com/keys

# 4. Add documents
# Put PDFs / .txt files into the data/ folder

# 5. Index everything (run as many times as you want)
python index.py

# 6. Start the chat UI
streamlit run app.py
```

All answers include clickable source citations with relevance scores.

Project Structure
```text
├── data/                  → drop your PDFs/text files here
├── chroma_db/             → auto-created persistent vector store
├── index.py               → builds/rebuilds the index
├── query.py               → CLI query interface
├── app.py                 → Streamlit chat UI
├── requirements.txt
├── .env-example
└── README.md
```

Deploy Your Own Live Demo (Free)

Push this repo to GitHub
Go to https://share.streamlit.io  
Connect your repo  
→ Deploy  
→ You get a public URL in < 60 seconds  

License
MIT © Darcio Pensky – feel free to fork and use in commercial projects.

Made in one day to level up my AI engineering portfolio.
Happy to answer questions – open an issue or DM me!
