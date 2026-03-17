# KB Kookmin Bank Q&A Chatbot 🤖

This is the KB Kookmin Bank Q&A Chatbot, built using Google Gemini API and FAISS. It provides quick and accurate answers to customer questions based on the bank's frequently asked questions (FAQ) data.


## ✨ Key Features

*   **Enhanced UI/UX**: A clean and intuitive chat interface with a design similar to a real banking app.
*   **Banking-Specific**: Provides answers specialized in KB Kookmin Bank's accounts, loans, foreign exchange, and app usage FAQs.
*   **Latest AI Technology**: Utilizes the Gemini-1.5-Flash model and embeddings for high-quality RAG (Retrieval-Augmented Generation).
*   **Detailed User Manual**: Provides `USER_MANUAL.md` guiding through the chatbot's features and usage.

## 🛠️ Technology Stack

*   **Backend**: [FastAPI](https://fastapi.tiangolo.com/) (Python 3.11+)
*   **LLM & Embedding**: [Google Gemini API](https://ai.google.dev/)
    *   Generative Model: `gemini-flash-latest`
    *   Embedding Model: `models/gemini-embedding-001`
*   **Vector Database**: [FAISS (Facebook AI Similarity Search)](https://github.com/facebookresearch/faiss)
*   **Frontend**: HTML, CSS, JavaScript
*   **Data Processing**: NumPy, Pickle, python-dotenv

## 📂 Project Structure

```text
RAG_System/
├── app/                  # FastAPI Application
│   ├── api/              # API Endpoints
│   ├── services/         # Core RAG Service Logic
│   └── main.py           # FastAPI App Entry Point
├── data/                 # Source Data (KB Kookmin Bank FAQ)
│   └── sample.txt
├── static/               # Web Static Files (UI)
│   ├── index.html
│   ├── style.css
│   └── script.js
├── vectorstore/          # Vector Index Storage
├── .env                  # Environment Variables File
├── USER_MANUAL.md        # User Manual
└── README.md             # Project Introduction
```

## 🚀 Getting Started

### 1. Environment Setup & Installation

Create a `.env` file in the project root and enter your API key obtained from [Google AI Studio](https://aistudio.google.com/).

```env
GOOGLE_API_KEY=your_api_key_here
```

Install the required packages (virtual environment recommended).

```bash
pip install fastapi uvicorn google-generativeai faiss-cpu numpy python-dotenv
```

### 2. Data Indexing (Create Vector DB)

Create a vector database based on the KB Kookmin Bank FAQ data stored in `data/sample.txt`.

```bash
python app/test/ingest.py
```
*   This process vectorizes the text via the Gemini embedding model and saves it in the `vectorstore/` folder.

### 3. Run the Server

Start the FastAPI server using Uvicorn.

```bash
uvicorn app.main:app --reload
```

Once the server is running, you can access the chatbot at `http://127.0.0.1:8000`.

## 💡 Usage

For detailed usage and feature introductions, please refer to the [User Manual (USER_MANUAL.md)](./USER_MANUAL.md).

## 📝 License
MIT License
