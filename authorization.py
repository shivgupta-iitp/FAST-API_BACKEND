from fastapi import FastAPI, Depends, HTTPException
from fastapi.security import APIKeyHeader
import uvicorn


app = FastAPI()


api_key_header = APIKeyHeader(
    name="X-API-Key"
)


# Pretend this is our database
#
# API Key       Role
# -------------------------
# free-123      free
# premium-456   premium
# admin-789     admin

users = {
    "free-123": "free",
    "premium-456": "premium",
    "admin-789": "admin"
}



# ----------------------------
# AUTHENTICATION
# ----------------------------

def get_user_role(
    api_key: str = Depends(api_key_header)
):

    # Find the user using API key
    role = users.get(api_key)

    # API key doesn't exist
    if role is None:

        raise HTTPException(
            status_code=401,
            detail="Invalid API key"
        )

    # Valid user
    return role



# ----------------------------
# AUTHORIZATION
# ----------------------------

@app.post("/premium-chat")
async def premium_chat(

    message: str,

    role: str = Depends(get_user_role)
):

    # User exists,
    # but do they have permission?
    if role not in ["premium", "admin"]:

        raise HTTPException(
            status_code=403,
            detail="Premium access required"
        )

    return {
        "answer":
        f"Premium AI answered: {message}"
    }




if __name__ == "__main__":
    uvicorn.run(
        "authorization:app",
        host="127.0.0.1",
        port=8080,
        reload=True
    )