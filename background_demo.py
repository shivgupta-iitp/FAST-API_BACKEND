
# from fastapi import FastAPI, BackgroundTasks
# import uvicorn

# app = FastAPI()


# # Function that saves a log
# def save_log(message: str):

#     # Open file in append mode
#     #
#     # "a" means:
#     # keep existing content and add new content
#     with open(
#         "chat_logs.txt",
#         "a",
#         encoding="utf-8"
#     ) as file:

#         # Save the message
#         file.write(message + "\n")


# @app.post("/chat")
# async def chat(
#     message: str,

#     # FastAPI provides BackgroundTasks
#     background_tasks: BackgroundTasks
# ):

#     # Fake AI response
#     answer = f"AI response for: {message}"

#     # Add logging as a background task
#     #
#     # The user does not need to wait
#     # for this task before receiving the response
#     background_tasks.add_task(
#         save_log,
#         message
#     )

#     return {
#         "answer": answer
#     }




# if __name__ == "__main__":
#     uvicorn.run(
#         "background_demo:app",
#         host="127.0.0.1",
#         port=8080,
#         reload=True
#     )




import time

from fastapi import FastAPI, BackgroundTasks
import uvicorn


app = FastAPI()


# ------------------------------------------------
# This represents a slow AI task
# ------------------------------------------------

def generate_ai_report(topic: str):

    print(f"Starting AI report for: {topic}")

    # Imagine an LLM is generating
    # a large report.
    #
    # We use sleep() to simulate
    # a slow AI operation.

    time.sleep(10)

    # Fake generated report

    report = f"""
    AI GENERATED REPORT

    Topic: {topic}

    This is the AI generated report
    about {topic}.
    """

    # Save the generated report

    with open(
        "report.txt",
        "w",
        encoding="utf-8"
    ) as file:

        file.write(report)

    print("Report generation completed!")


# ------------------------------------------------
# API Endpoint
# ------------------------------------------------

@app.post("/generate-report")
async def generate_report(
    topic: str,
    background_tasks: BackgroundTasks
):

    # Tell FastAPI:
    #
    # Run generate_ai_report()
    # AFTER sending the response to the user.

    background_tasks.add_task(
        generate_ai_report,
        topic
    )

    # The user receives this immediately.
    #
    # They do NOT wait 10 seconds.

    return {
        "message": "Report generation started!",
        "topic": topic
    }


# ------------------------------------------------
# Run FastAPI
# ------------------------------------------------

if __name__ == "__main__":

    uvicorn.run(
        "background_demo:app",
        host="127.0.0.1",
        port=8080,
        reload=True
    )