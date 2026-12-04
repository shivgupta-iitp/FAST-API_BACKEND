from fastapi import FastAPI
import uvicorn
from pydantic import BaseModel, Field

app = FastAPI()


class ChatRequest(BaseModel):
    # message must:
    # - be a string
    # - contain at least 1 character
    # - contain at most 2000 characters
    message: str = Field(
        min_length=1,
        max_length=2000
    )


    # temperature must:
    # - be a number
    # - be >= 0
    # - be <= 2
    #
    # default value is 0.7
    temperature: float = Field(
        default=0.7,
        ge=0,
        le=2
    )



# Define outgoing response structure
class ChatResponse(BaseModel):

    # AI-generated answer
    answer: str

    # Model name
    model: str




@app.post("/chat",response_model=ChatResponse)
async def chat(
    # FastAPI automatically validates
    # incoming JSON against ChatRequest
    request: ChatRequest
):

    # Access validated fields
    print(request.message)
    print(request.temperature)

    # Fake LLM answer
    answer = (
        f"You asked: {request.message}"
    )

    # Return a validated response
    return ChatResponse(
        answer=answer,
        model="demo-model"
    )




if __name__ == "__main__":
    uvicorn.run(
        "pydantic_validation:app",
        host="127.0.0.1",
        port=8080,
        reload=True
    )