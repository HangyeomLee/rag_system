import os
import faiss
import pickle
import numpy as np
import google.generativeai as genai
from dotenv import load_dotenv

# Load configuration
BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
load_dotenv(os.path.join(BASE_DIR, ".env"))

# Configure Gemini API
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
        """Vectorizes text using the Gemini embedding model."""
        result = genai.embed_content(
            model="models/gemini-embedding-001",
            content=text,
            task_type="retrieval_query"
        )
        return result['embedding']

    def get_answer(self, question: str):
        if not google_api_key:
            return "GOOGLE_API_KEY is not set in the .env file. Please issue a key from [Google AI Studio](https://aistudio.google.com/) and add it."

        if not self.index or not self.chunks:
            return "System is preparing. Please check the vector database."

        try:
            # 1. Embed question (using Gemini)
            q_embedding = self.get_embedding(question)
            q_vector = np.array([q_embedding]).astype("float32")

            # 2. Search for similar documents
            distances, indices = self.index.search(q_vector, k=3)

            context_list = []
            for idx in indices[0]:
                if idx != -1:
                    context_list.append(self.chunks[idx])

            context = "\n".join(context_list)

            # 3. Generate answer using Gemini Pro
            model = genai.GenerativeModel("gemini-flash-latest")
            prompt = f"""
            You are the 'KB Kookmin Bank AI Chatbot'. Your role is to answer user questions based on the provided KB Kookmin Bank related context.
            - Use only the information available in the context to provide clear, friendly, and detailed answers to the questions.
            - If step-by-step guidance is needed, use a list format for easy understanding.
            - If you cannot find the answer to the question within the context, please honestly reply, "I'm sorry, but I don't have information regarding your inquiry. Do you have any other questions?" Do not make up information.
            - Always answer in the language the question was asked (Korean).

            [Context]
            {context}

            [Question]
            {question}

            [Answer]
            """

            response = model.generate_content(prompt)
            return response.text

        except Exception as e:
            return f"An error occurred: {str(e)}"
rag_service = RAGService()
