from pathlib import Path

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import FileResponse, StreamingResponse

from chat_controller import ChatController
from chat_service import ChatService


BASE_DIR = Path(__file__).resolve().parent

app = FastAPI(
    title="Tomato Support API",
    description="Streaming AI customer-support chatbot built with FastAPI and OpenAI.",
    version="1.0.0",
)

chat_service = ChatService()
chat_controller = ChatController(chat_service)


@app.get("/", include_in_schema=False)
async def frontend():
    return FileResponse(BASE_DIR / "index.html")


@app.get("/health")
async def health():
    return {"status": "ok"}


@app.post("/api/chat")
async def chat(request: Request):
    message = (await request.body()).decode("utf-8").strip()

    if not message:
        raise HTTPException(status_code=400, detail="Message cannot be empty")

    async def response_stream():
        async for chunk in chat_controller.chat(message):
            yield chunk

    return StreamingResponse(
        response_stream(),
        media_type="text/plain; charset=utf-8",
    )
