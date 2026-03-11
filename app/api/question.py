from fastapi import APIRouter
from app.schemas.question import QuestionRequest, QuestionResponse
from app.services.rag_service import rag_service

router = APIRouter()

@router.post("/question", response_model=QuestionResponse)
def ask_question(request: QuestionRequest):
    # RAG 서비스 호출하여 답변 생성
    answer = rag_service.get_answer(request.question)
    
    return QuestionResponse(
        question=request.question,
        message=answer
    )
