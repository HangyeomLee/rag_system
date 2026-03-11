from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from app.api.question import router as question_router
import os

app = FastAPI(title="RAG System API")

# 라우터 등록
app.include_router(question_router, prefix="/api")

# 정적 파일 서빙 (static 디렉토리)
static_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "static")
app.mount("/static", StaticFiles(directory=static_dir), name="static")

@app.get("/")
def root():
    return FileResponse(os.path.join(static_dir, "index.html"))
