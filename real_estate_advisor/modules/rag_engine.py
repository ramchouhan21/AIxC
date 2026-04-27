import os
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

# Initialize the model (using a lightweight model for fast embeddings)
model = SentenceTransformer('all-MiniLM-L6-v2')

DATA_DIR = os.path.join(os.path.dirname(__file__), "..", "data")
FAISS_INDEX_PATH = os.path.join(DATA_DIR, "faiss_index.bin")
TEXTS_PATH = os.path.join(DATA_DIR, "legal_docs.txt")

def get_texts():
    if not os.path.exists(TEXTS_PATH):
        raise FileNotFoundError(f"Knowledge base file not found at: {TEXTS_PATH}")
    with open(TEXTS_PATH, 'r', encoding='utf-8') as f:
        return [line.strip() for line in f.readlines() if line.strip()]

def build_index():
    texts = get_texts()
    
    # Generate embeddings
    embeddings = model.encode(texts)
    
    # Create FAISS index
    dimension = embeddings.shape[1]
    index = faiss.IndexFlatL2(dimension)
    index.add(np.array(embeddings))
    
    # Save the index
    faiss.write_index(index, FAISS_INDEX_PATH)
    return index, texts

def retrieve_context(query, k=3):
    # Build the index if it doesn't exist
    if not os.path.exists(FAISS_INDEX_PATH) or not os.path.exists(TEXTS_PATH):
        index, texts = build_index()
    else:
        index = faiss.read_index(FAISS_INDEX_PATH)
        texts = get_texts()
        
    query_vector = model.encode([query])
    distances, indices = index.search(np.array(query_vector), k)
    
    results = [texts[i] for i in indices[0] if i < len(texts)]
    return "\n- ".join(results)
