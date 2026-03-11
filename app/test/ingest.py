import os
import faiss
import numpy as np
import pickle
import google.generativeai as genai
from dotenv import load_dotenv

# 설정 로드
BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
load_dotenv(os.path.join(BASE_DIR, ".env"))

# Gemini API 설정
google_api_key = os.getenv("GOOGLE_API_KEY")
if not google_api_key:
    print("Error: GOOGLE_API_KEY가 .env 파일에 설정되지 않았습니다.")
else:
    genai.configure(api_key=google_api_key)

# 경로 설정
DATA_PATH = os.path.join(BASE_DIR, "data", "sample.txt")
VECTOR_PATH = os.path.join(BASE_DIR, "vectorstore", "faiss.index")
CHUNK_PATH = os.path.join(BASE_DIR, "vectorstore", "chunks.pkl")

CHUNK_SIZE = 300

def ingest():
    if not google_api_key:
        print("API 키가 설정되지 않아 작업을 중단합니다.")
        return

    # 1. 텍스트 데이터 로드
    if not os.path.exists(DATA_PATH):
        print(f"Error: {DATA_PATH} 파일을 찾을 수 없습니다.")
        return

    with open(DATA_PATH, "r", encoding="utf-8") as f:
        text = f.read()
    print(f"문서 길이: {len(text)} 자")

    # 2. 텍스트 청크(Chunk) 생성
    chunks = [text[i:i+CHUNK_SIZE] for i in range(0, len(text), CHUNK_SIZE)]
    print(f"생성된 청크 수: {len(chunks)} 개")

    # 3. Gemini 임베딩 생성
    embeddings = []
    print("임베딩 생성 중...")
    for chunk in chunks:
        result = genai.embed_content(
            model="models/gemini-embedding-001",
            content=chunk,
            task_type="retrieval_document"
        )
        embeddings.append(result['embedding'])
    
    # 4. 벡터DB(FAISS) 인덱스 생성 및 저장
    dim = len(embeddings[0])
    index = faiss.IndexFlatL2(dim)
    index.add(np.array(embeddings).astype("float32"))

    os.makedirs(os.path.dirname(VECTOR_PATH), exist_ok=True)
    faiss.write_index(index, VECTOR_PATH)

    # 5. 청크 데이터 저장
    with open(CHUNK_PATH, "wb") as f:
        pickle.dump(chunks, f)

    print("Gemini 임베딩 기반 벡터 인덱스 생성이 완료되었습니다!")

if __name__ == "__main__":
    ingest()
