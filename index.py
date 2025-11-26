from llama_index.core import VectorStoreIndex, SimpleDirectoryReader, Settings
from llama_index.core.node_parser import SentenceSplitter
from llama_index.llms.groq import Groq
from llama_index.embeddings.huggingface import HuggingFaceEmbedding
from llama_index.vector_stores.chroma import ChromaVectorStore
import chromadb
from dotenv import load_dotenv
import os

load_dotenv()

# 1. Choose a fast local embedding model (runs on CPU in <1s per page)
Settings.embed_model = HuggingFaceEmbedding(
    model_name="BAAI/bge-small-en-v1.5"  # Top open-source embedding model 2025
)

# 2. Use Groq's Llama-3–70B or Mixtral (change as you like)
Settings.llm = Groq(model="llama-3.3-70b-versatile", api_key=os.getenv("GROQ_API_KEY"))

# 3. Load documents
print("Loading documents...")
documents = SimpleDirectoryReader("data").load_data()

# 4. Split into chunks
splitter = SentenceSplitter(chunk_size=512, chunk_overlap=50)
nodes = splitter.get_nodes_from_documents(documents)

# 5. Set up Chroma (in-memory for now, persists automatically)
chroma_client = chromadb.PersistentClient(path="./chroma_db")
chroma_collection = chroma_client.get_or_create_collection("rag_resume_demo")

vector_store = ChromaVectorStore(chroma_collection=chroma_collection)
index = VectorStoreIndex(nodes=nodes, vector_store=vector_store)

print("Indexing complete! Ready to query.")
print("Run: python query.py \"your question here\"")