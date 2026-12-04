import asyncio
import time

from fastapi import FastAPI
import uvicorn

app = FastAPI()


# --------------------------------------------------
# Imagine each function is calling an external LLM API
# --------------------------------------------------

async def call_openai():
    print("OpenAI started...")

    # Imagine OpenAI takes 5 seconds to respond
    await asyncio.sleep(5)

    print("OpenAI completed!")

    return "Response from OpenAI"


async def call_gemini():
    print("Gemini started...")

    # Imagine Gemini takes 5 seconds to respond
    await asyncio.sleep(5)

    print("Gemini completed!")

    return "Response from Gemini"


async def call_groq():
    print("Groq started...")

    # Imagine Groq takes 5 seconds to respond
    await asyncio.sleep(5)

    print("Groq completed!")

    return "Response from Groq"


@app.get("/async")
async def asynchronous_example():

    start_time = time.time()

    # asyncio.gather() runs all these tasks concurrently
    #
    # Instead of:
    # OpenAI -> wait 5 sec
    # Gemini -> wait 5 sec
    # Groq   -> wait 5 sec
    #
    # They all start together!

    results = await asyncio.gather(
        call_openai(),
        call_gemini(),
        call_groq()
    )

    end_time = time.time()

    return {
        "openai": results[0],
        "gemini": results[1],
        "groq": results[2],
        "total_time": f"{end_time - start_time:.2f} seconds"
    }


if __name__ == "__main__":
    uvicorn.run(
        "asynchronous_demo:app",
        host="127.0.0.1",
        port=8080,
        reload=True
    )