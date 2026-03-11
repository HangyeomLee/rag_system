# Gemini RAG System 🚀

Google Gemini API와 FAISS(Vector DB)를 활용한 간단하고 강력한 **RAG(Retrieval-Augmented Generation, 검색 증강 생성)** 시스템입니다. 사용자가 제공한 텍스트 데이터를 기반으로 질문에 답변하며, 최신 LLM인 Gemini-1.5-Flash 모델을 사용하여 빠르고 정확한 응답을 제공합니다.

## 🛠 주요 기술 스택

*   **Backend**: [FastAPI](https://fastapi.tiangolo.com/) (Python 3.11+)
*   **LLM & Embedding**: [Google Gemini API](https://ai.google.dev/)
    *   Generative Model: `gemini-flash-latest` (1.5 Flash)
    *   Embedding Model: `models/gemini-embedding-001`
*   **Vector Database**: [FAISS (Facebook AI Similarity Search)](https://github.com/facebookresearch/faiss)
*   **Data Processing**: NumPy, Pickle, python-dotenv

## 📂 프로젝트 구조

```text
RAG_System/
├── app/
│   ├── api/            # API 라우터 (질문 처리 엔드포인트)
│   ├── core/           # 설정 및 구성 (config.py)
│   ├── schemas/        # 데이터 검증 (Pydantic 모델)
│   ├── services/       # RAG 핵심 로직 (검색 및 답변 생성)
│   ├── test/           # 데이터 전처리 및 인덱싱 스크립트 (ingest.py)
│   └── main.py         # FastAPI 애플리케이션 진입점
├── data/               # 소스 데이터 (sample.txt)
├── static/             # 정적 웹 페이지 (index.html)
├── vectorstore/        # 저장된 벡터 인덱스 (faiss.index, chunks.pkl)
├── .env                # 환경 변수 (API 키 설정)
└── README.md           # 프로젝트 문서
```

## 🚀 시작하기

### 1. 환경 설정 및 설치

먼저 프로젝트 루트 폴더에 `.env` 파일을 생성하고 [Google AI Studio](https://aistudio.google.com/)에서 발급받은 API 키를 입력하세요.

```env
GOOGLE_API_KEY=your_api_key_here
```

필요한 패키지를 설치합니다 (가상 환경 권장):

```bash
pip install fastapi uvicorn google-generativeai faiss-cpu numpy python-dotenv
```

### 2. 데이터 인덱싱 (Vector DB 생성)

`data/sample.txt` 파일에 답변의 근거가 될 텍스트 데이터를 넣은 후, 아래 명령어를 실행하여 벡터 데이터베이스를 생성합니다.

```bash
python app/test/ingest.py
```
*   이 과정에서 Gemini 임베딩 모델을 통해 텍스트가 벡터화되어 `vectorstore/` 폴더에 저장됩니다.

### 3. 서버 실행

Uvicorn을 사용하여 FastAPI 서버를 실행합니다.

```bash
uvicorn app.main:app --reload
```

서버가 실행되면 `http://127.0.0.1:8000`에서 확인할 수 있습니다.

## 💡 사용 방법

### API 엔드포인트: `POST /api/question`

사용자의 질문을 받아 관련 문맥을 검색하고 답변을 반환합니다.

**Request Body:**
```json
{
  "question": "프로젝트의 주요 기능이 뭐야?"
}
```

**Response Example:**
```json
{
  "answer": "이 프로젝트는 Gemini API와 FAISS를 활용하여..."
}
```

## 📝 라이선스
MIT License
