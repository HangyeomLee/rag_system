import os
import faiss
import numpy as np
import pickle
import google.generativeai as genai
from dotenv import load_dotenv

# Load configuration
BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
load_dotenv(os.path.join(BASE_DIR, ".env"))

# Configure Gemini API
google_api_key = os.getenv("GOOGLE_API_KEY")
if not google_api_key:
    print("Error: GOOGLE_API_KEY is not set in the .env file.")
else:
    genai.configure(api_key=google_api_key)

# Path settings
DATA_PATH = os.path.join(BASE_DIR, "data", "sample.txt")
VECTOR_PATH = os.path.join(BASE_DIR, "vectorstore", "faiss.index")
CHUNK_PATH = os.path.join(BASE_DIR, "vectorstore", "chunks.pkl")

CHUNK_SIZE = 300

def ingest():
    if not google_api_key:
        print("API key is not set, stopping operation.")
        return

    # 1. Load text data
    if not os.path.exists(DATA_PATH):
        print(f"Error: {DATA_PATH} file not found.")
        return

    with open(DATA_PATH, "r", encoding="utf-8") as f:
        text = f.read()
    print(f"Document length: {len(text)} characters")

    # 2. Create text chunks
    chunks = [text[i:i+CHUNK_SIZE] for i in range(0, len(text), CHUNK_SIZE)]
    print(f"Number of chunks created: {len(chunks)}")

    # 3. Generate Gemini embeddings
    embeddings = []
    print("Generating embeddings...")
    for chunk in chunks:
        result = genai.embed_content(
            model="models/gemini-embedding-001",
            content=chunk,
            task_type="retrieval_document"
        )
        embeddings.append(result['embedding'])
    
    # 4. Create and save Vector DB (FAISS) index
    dim = len(embeddings[0])
    index = faiss.IndexFlatL2(dim)
    index.add(np.array(embeddings).astype("float32"))

    os.makedirs(os.path.dirname(VECTOR_PATH), exist_ok=True)
    faiss.write_index(index, VECTOR_PATH)

    # 5. Save chunk data
    with open(CHUNK_PATH, "wb") as f:
        pickle.dump(chunks, f)

    print("Gemini embedding-based vector index creation completed!")

if __name__ == "__main__":
    ingest()
