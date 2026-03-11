# Gemini RAG System 🚀

A simple yet powerful **RAG (Retrieval-Augmented Generation)** system built using the Google Gemini API and FAISS (Vector DB). It answers questions based on user-provided text data, utilizing the latest Gemini-1.5-Flash model for fast and accurate responses.

## 🛠 Key Technology Stack

*   **Backend**: [FastAPI](https://fastapi.tiangolo.com/) (Python 3.11+)
*   **LLM & Embedding**: [Google Gemini API](https://ai.google.dev/)
    *   Generative Model: `gemini-flash-latest` (1.5 Flash)
    *   Embedding Model: `models/gemini-embedding-001`
*   **Vector Database**: [FAISS (Facebook AI Similarity Search)](https://github.com/facebookresearch/faiss)
*   **Data Processing**: NumPy, Pickle, python-dotenv

## 📂 Project Structure

```text
RAG_System/
├── app/
│   ├── api/            # API Routers (Question processing endpoints)
│   ├── core/           # Configuration (config.py)
│   ├── schemas/        # Data validation (Pydantic models)
│   ├── services/       # Core RAG logic (Search & Answer generation)
│   ├── test/           # Data preprocessing & indexing scripts (ingest.py)
│   └── main.py         # FastAPI application entry point
├── data/               # Source data (sample.txt)
├── static/             # Static web pages (index.html)
├── vectorstore/        # Stored vector indices (faiss.index, chunks.pkl)
├── .env                # Environment variables (API Key configuration)
└── README.md           # Project documentation
```

## 🚀 Getting Started

### 1. Environment Setup & Installation

First, create a `.env` file in the project root directory and enter your API key obtained from [Google AI Studio](https://aistudio.google.com/).

```env
GOOGLE_API_KEY=your_api_key_here
```

Install the required packages (Virtual environment recommended):

```bash
pip install fastapi uvicorn google-generativeai faiss-cpu numpy python-dotenv
```

### 2. Data Indexing (Create Vector DB)

Place the text data you want to use as a source in the `data/sample.txt` file, then run the command below to create the vector database.

```bash
python app/test/ingest.py
```
*   This process vectorizes the text via the Gemini embedding model and saves it in the `vectorstore/` folder.

### 3. Run the Server

Start the FastAPI server using Uvicorn.

```bash
uvicorn app.main:app --reload
```

Once the server is running, you can access it at `http://127.0.0.1:8000`.

## 💡 Usage

### API Endpoint: `POST /api/question`

Receives a user's question, searches for relevant context, and returns an answer.

**Request Body:**
```json
{
  "question": "What are the main features of this project?"
}
```

**Response Example:**
```json
{
  "answer": "This project utilizes the Gemini API and FAISS to..."
}
```

## 📝 License
MIT License
