from fastapi import APIRouter
from app.schemas.question import QuestionRequest, QuestionResponse
from app.services.rag_service import rag_service

router = APIRouter()

@router.post("/question", response_model=QuestionResponse)
def ask_question(request: QuestionRequest):
    # Call RAG service to generate answer
    answer = rag_service.get_answer(request.question)
    
    return QuestionResponse(
        question=request.question,
        message=answer
    )
