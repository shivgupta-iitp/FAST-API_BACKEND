from fastapi import FastAPI
import uvicorn
from config import settings

app = FastAPI(
    title=settings.app_name
)


@app.get("/config")
async def show_config():

    # Returning non-sensitive values is okay
    return {

        "app":
        settings.app_name,

        "environment":
        settings.environment,

        "model":
        settings.llm_model
    }




if __name__ == "__main__":
    uvicorn.run(
        "environment_demo:app",
        host="127.0.0.1",
        port=8080,
        reload=True
    )