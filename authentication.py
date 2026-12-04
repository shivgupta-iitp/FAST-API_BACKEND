from fastapi import FastAPI, Depends, HTTPException
from fastapi.security import APIKeyHeader
import uvicorn


app = FastAPI()

# Our secret API key
# Hard-coded only for learning
API_KEY = "bappy123"

# Tell FastAPI that the API key
# should come from this HTTP header:
#
# X-API-Key: my-secret-key
api_key_header = APIKeyHeader(
    name="X-API-Key"
)



# This function checks the API key
def verify_api_key(
    api_key: str = Depends(api_key_header)
):

    # Is the provided key correct?
    if api_key != API_KEY:

        # No → Reject the request
        raise HTTPException(
            status_code=401,
            detail="Invalid API key"
        )

    # Yes → Allow the request
    return api_key




@app.post("/secure-chat")
async def secure_chat(

    message: str,

    # Before running secure_chat(),
    # FastAPI runs verify_api_key()
    api_key: str = Depends(verify_api_key)
):

    return {
        "answer":
        f"Secure AI response for: {message}"
    }



if __name__ == "__main__":
    uvicorn.run(
        "authentication:app",
        host="127.0.0.1",
        port=8080,
        reload=True
    )