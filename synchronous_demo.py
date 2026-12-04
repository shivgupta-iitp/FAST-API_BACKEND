import time 
from fastapi import FastAPI
import uvicorn


app = FastAPI()


@app.get("/sync")
def synchronous_example():
    # Print when the task starts
    print("Task started")

    # Simulate a slow operation
    #
    # time.sleep() blocks this execution
    # for 5 seconds
    time.sleep(5)

    print("Task completed")

    # Response is returned only after
    # the slow operation finishes
    return {
        "message": "Synchronous task completed"
    }




if __name__ == "__main__":
    uvicorn.run(
        "synchronous_demo:app",
        host="127.0.0.1",
        port=8080,
        reload=True
    )