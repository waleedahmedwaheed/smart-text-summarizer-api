from fastapi import FastAPI
from app.schemas import SummarizeRequest, SummarizeResponse
from app.summarizer import summarize_text

app = FastAPI(
    title="Smart Text Summarizer API",
    description="Summarize long articles using AI",
    version="1.0.0"
)

@app.post("/summarize", response_model=SummarizeResponse)
def summarize(request: SummarizeRequest):
    summary = summarize_text(request.text)
    return SummarizeResponse(summary=summary)
