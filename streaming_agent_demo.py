import asyncio
from fastapi import FastAPI
from fastapi.responses import StreamingResponse
import uvicorn

app = FastAPI()



async def run_agent():

    # Simulated agent workflow
    steps = [
        "Understanding your question...",
        "Searching knowledge base...",
        "Calling external tool...",
        "Analyzing tool result...",
        "Generating final answer..."
    ]

    # Stream each workflow step
    for step in steps:

        await asyncio.sleep(1)

        yield f"data: {step}\n\n"

    # Send final answer
    yield (
        "data: Final answer: "
        "Here is what I found.\n\n"
    )



@app.get("/agent-stream")
async def stream_response():

    return StreamingResponse(
        run_agent(),
        media_type="text/event-stream"
    )




if __name__ == "__main__":
    uvicorn.run(
        "streaming_agent_demo:app",
        host="127.0.0.1",
        port=8080,
        reload=True
    )