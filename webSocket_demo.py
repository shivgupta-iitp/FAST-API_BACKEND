import asyncio
import uvicorn
from fastapi import FastAPI, WebSocket
from fastapi.responses import HTMLResponse


app = FastAPI()



# ----------------------------------------
# Simple browser UI for testing WebSocket
# ----------------------------------------

@app.get("/")
async def home():

    return HTMLResponse("""
    <!DOCTYPE html>

    <html>

    <head>
        <title>WebSocket AI Chat</title>
    </head>

    <body>

        <h2>WebSocket AI Chat</h2>

        <input
            id="message"
            type="text"
            placeholder="Enter your message"
        >

        <button onclick="sendMessage()">
            Send
        </button>

        <ul id="messages"></ul>


        <script>

            // Connect to our FastAPI WebSocket
            const socket =
                new WebSocket(
                    "ws://127.0.0.1:8080/ws/chat"
                );


            // This runs when connection is successful
            socket.onopen = function() {

                addMessage(
                    "Connected to AI Server!"
                );

            };


            // This runs whenever
            // the server sends us a message
            socket.onmessage = function(event) {

                addMessage(
                    "AI: " + event.data
                );

            };


            // Send message to server
            function sendMessage() {

                const input =
                    document.getElementById(
                        "message"
                    );

                const message = input.value;

                socket.send(message);

                addMessage(
                    "You: " + message
                );

                input.value = "";

            }


            // Display message on screen
            function addMessage(message) {

                const li =
                    document.createElement("li");

                li.textContent = message;

                document
                    .getElementById("messages")
                    .appendChild(li);

            }

        </script>

    </body>

    </html>
    """)



@app.websocket("/ws/chat")
async def chat(websocket: WebSocket):
    # Step 1:
    # Accept the connection from the client
    await websocket.accept()

    # Step 2:
    # Keep the connection open
    while True:

        # Step 3:
        # Wait for the user to send a message
        message = await websocket.receive_text()

        # Step 4:
        # Tell the user that we received the message
        await websocket.send_text(
            "Message received!"
        )

        # Pretend our AI is processing
        await asyncio.sleep(1)

        # Step 5:
        # Send a progress update
        await websocket.send_text(
            "AI is thinking..."
        )

        await asyncio.sleep(2)

        # Step 6:
        # Send the final response
        await websocket.send_text(
            f"AI answer for: {message}"
        )



if __name__ == "__main__":
    uvicorn.run(
        "webSocket_demo:app",
        host="127.0.0.1",
        port=8080,
        reload=True
    )