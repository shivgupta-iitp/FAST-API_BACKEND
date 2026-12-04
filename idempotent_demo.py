from typing import Annotated
import uvicorn
from fastapi import (
    FastAPI,
    Header
)


app = FastAPI()



# Remember previously processed requests
#
# Production systems should use
# shared/durable storage
idempotency_store = {}



@app.post("/generate")
async def generate(

    message: str,

    # Read header:
    #
    # Idempotency-Key: abc123
    idempotency_key: Annotated[
        str,
        Header()
    ]
):

    # STEP 1:
    # Have we processed this key before?

    if (
        idempotency_key
        in idempotency_store
    ):

        print(
            "Duplicate request detected."
        )

        # Return previous result
        # without calling the LLM again
        return idempotency_store[
            idempotency_key
        ]


    # STEP 2:
    # New request

    print(
        "New request. Calling LLM..."
    )

    # Fake expensive LLM result
    result = {
        "answer":
        f"AI generated result for: {message}"
    }


    # STEP 3:
    # Store result

    idempotency_store[
        idempotency_key
    ] = result


    # STEP 4:
    # Return result

    return result




if __name__ == "__main__":
    uvicorn.run(
        "idempotent_demo:app",
        host="127.0.0.1",
        port=8080,
        reload=True
    )