from fastapi import FastAPI
import uvicorn


app = FastAPI(
    title="Production AI API",
    version="1.0.0",
)


@app.get("/")
def home():

    return {"message": "Welcome to the Production AI API!"}




if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="127.0.0.1",
        port=8080,
        reload=True
    )