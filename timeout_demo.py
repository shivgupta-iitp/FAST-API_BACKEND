import asyncio

from fastapi import (
    FastAPI,
    HTTPException
)
import uvicorn


app = FastAPI()


async def slow_llm():

    # Simulate 10-second LLM call
    await asyncio.sleep(4)

    return "AI response"


@app.get("/timeout-example")
async def timeout_example():

    try:

        # Run slow_llm(),
        # but wait maximum 5 seconds
        result = await asyncio.wait_for(

            slow_llm(),

            timeout=5
        )

        return {
            "answer": result
        }

    except asyncio.TimeoutError:

        # Return controlled error
        # when time limit is exceeded
        raise HTTPException(
            status_code=504,
            detail="LLM request timed out"
        )




if __name__ == "__main__":

    uvicorn.run(
        "timeout_demo:app",
        host="127.0.0.1",
        port=8080,
        reload=True
    )