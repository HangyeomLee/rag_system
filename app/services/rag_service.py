import os
import faiss
import pickle
import numpy as np
import google.generativeai as genai
from dotenv import load_dotenv

# 설정 로드
BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
load_dotenv(os.path.join(BASE_DIR, ".env"))

# Gemini API 설정
google_api_key = os.getenv("GOOGLE_API_KEY")
if google_api_key:
    genai.configure(api_key=google_api_key)

VECTOR_PATH = os.path.join(BASE_DIR, "vectorstore", "faiss.index")
CHUNK_PATH = os.path.join(BASE_DIR, "vectorstore", "chunks.pkl")

class RAGService:
    def __init__(self):
        self.index = None
        self.chunks = None
        self.load_vectorstore()

    def load_vectorstore(self):
        if os.path.exists(VECTOR_PATH) and os.path.exists(CHUNK_PATH):
            self.index = faiss.read_index(VECTOR_PATH)
            with open(CHUNK_PATH, "rb") as f:
                self.chunks = pickle.load(f)
        else:
            print(f"Warning: Vectorstore not found at {VECTOR_PATH}")

    def get_embedding(self, text: str):
        """Gemini 임베딩 모델을 사용하여 텍스트를 벡터화합니다."""
        result = genai.embed_content(
            model="models/embedding-001",
            content=text,
            task_type="retrieval_query"
        )
        return result['embedding']

    def get_answer(self, question: str):
        if not google_api_key:
            return "GOOGLE_API_KEY가 .env 파일에 설정되지 않았습니다. [Google AI Studio](https://aistudio.google.com/)에서 키를 발급받아 추가해 주세요."

        if not self.index or not self.chunks:
            return "시스템 준비 중입니다. 벡터 데이터베이스를 확인해 주세요."

        try:
            # 1. 질문 임베딩 (Gemini 사용)
            q_embedding = self.get_embedding(question)
            q_vector = np.array([q_embedding]).astype("float32")

            # 2. 유사 문서 검색
            distances, indices = self.index.search(q_vector, k=3)
            
            context_list = []
            for idx in indices[0]:
                if idx != -1:
                    context_list.append(self.chunks[idx])
            
            context = "\n".join(context_list)

            # 3. Gemini Pro를 사용하여 답변 생성
            model = genai.GenerativeModel("gemini-1.5-flash")
            prompt = f"""
            당신은 질문에 답변하는 도우미입니다. 아래 제공된 문맥(Context)만을 사용하여 질문에 답변하세요.
            만약 답을 모른다면 모른다고 말하고, 억지로 답변을 지어내지 마세요.
            최대한 친절하고 상세하게 한국어로 답변해 주세요.

            [Context]
            {context}

            [Question]
            {question}

            [Answer]
            """
            
            response = model.generate_content(prompt)
            return response.text

        except Exception as e:
            return f"오류가 발생했습니다: {str(e)}"

rag_service = RAGService()
