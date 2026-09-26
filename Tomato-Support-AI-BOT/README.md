# 🍅 Tomato Support — FastAPI AI Chatbot

> A lightweight AI-powered customer-support chatbot built with **FastAPI, OpenAI, asynchronous Python, HTTP streaming, HTML, CSS, and JavaScript**.

Tomato Support is an educational AI chatbot project that demonstrates how to build a complete frontend-to-LLM application with a clean backend structure.

The application provides a browser-based chat interface where users can send messages and receive AI-generated responses **streamed in real time** instead of waiting for the complete response.

---

## 📌 Project Overview

Tomato Support is designed around a simple layered architecture:

```text
┌─────────────────────────────┐
│         Browser             │
│     HTML + CSS + JavaScript │
└──────────────┬──────────────┘
               │
               │ POST /api/chat
               ▼
┌─────────────────────────────┐
│          FastAPI            │
│       HTTP API Layer        │
└──────────────┬──────────────┘
               │
               ▼
┌─────────────────────────────┐
│      ChatController         │
│      Request Delegation     │
└──────────────┬──────────────┘
               │
               ▼
┌─────────────────────────────┐
│        ChatService          │
│  Prompt + History + OpenAI  │
└──────────────┬──────────────┘
               │
               ▼
┌─────────────────────────────┐
│        OpenAI API           │
│       gpt-4o-mini           │
└──────────────┬──────────────┘
               │
               │ streamed chunks
               ▼
┌─────────────────────────────┐
│          Browser            │
│   Real-time response UI     │
└─────────────────────────────┘
```

The project demonstrates several practical AI-engineering concepts:

- FastAPI backend development
- REST-style API endpoints
- OpenAI API integration
- System prompting
- Conversation history
- Asynchronous Python
- Streaming LLM responses
- Async generators
- Frontend/backend communication
- Browser `fetch()` requests
- HTTP response streaming
- Error handling
- Dependency injection
- Basic layered architecture

---

# ✨ Features

## 🤖 AI Chatbot

The application uses OpenAI to generate chatbot responses.

The backend sends:

- a system instruction
- the conversation history
- the user's latest message

to the OpenAI Responses API.

---

## ⚡ Streaming Responses

Instead of waiting for the entire AI response, the backend streams generated text as it becomes available.

The flow is:

```text
OpenAI
   ↓
text chunk
   ↓
ChatService
   ↓
FastAPI StreamingResponse
   ↓
Browser
   ↓
message bubble updated
```

This makes the chatbot feel much more responsive.

---

## 💬 Conversation History

The backend maintains an in-memory conversation history.

A conversation is represented conceptually as:

```python
[
    {
        "role": "user",
        "content": "Hello"
    },
    {
        "role": "assistant",
        "content": "Hi! How can I help?"
    }
]
```

The history is supplied to the model during subsequent requests so the assistant can use previous messages as context.

---

## 🎨 Responsive Chat Interface

The frontend includes:

- Tomato-themed branding
- Chat message bubbles
- User/assistant message distinction
- Typing animation
- Auto-scroll
- Send button
- Enter-key submission
- Error messages
- Mobile-responsive layout

---

## 🔌 FastAPI Backend

The backend exposes:

```text
POST /api/chat
```

and also provides:

```text
GET /
GET /health
```

The root route serves the frontend.

The health endpoint can be used to verify that the backend is running.

---

# 🏗️ Architecture

The backend follows a small layered architecture.

```text
main.py
   │
   ▼
ChatController
   │
   ▼
ChatService
   │
   ▼
OpenAI API
```

### `main.py`

Responsible for:

- Creating the FastAPI application
- Configuring application metadata
- Creating the service
- Creating the controller
- Serving `index.html`
- Defining HTTP endpoints
- Returning streaming responses

### `chat_controller.py`

Responsible for:

- Receiving the chat request from the API layer
- Delegating the request to `ChatService`

The controller intentionally contains very little business logic.

### `chat_service.py`

Responsible for the chatbot logic:

- OpenAI client
- System prompt
- Conversation history
- OpenAI Responses API request
- Streaming events
- Building the complete assistant response

### `index.html`

Contains the complete frontend:

- HTML structure
- CSS styling
- JavaScript application logic
- API request
- Streaming response handling
- Error handling

### `requirements.txt`

Contains the Python dependencies required by the application.

---

# 📁 Project Structure

```text
tomato-support-fastapi/
│
├── main.py
│
├── chat_controller.py
│
├── chat_service.py
│
├── index.html
│
├── requirements.txt
│
├── .gitignore
│
└── README.md
```

---

# 📄 File Responsibilities

| File | Purpose |
|---|---|
| `main.py` | FastAPI application and API routes |
| `chat_controller.py` | Controller layer |
| `chat_service.py` | OpenAI integration and chatbot logic |
| `index.html` | Frontend UI, CSS, and JavaScript |
| `requirements.txt` | Python dependencies |
| `.gitignore` | Prevents secrets, virtual environments, and generated files from being committed |
| `README.md` | Project documentation |

---

# 🔄 Complete Request Flow

Suppose the user types:

```text
What is artificial intelligence?
```

## Step 1 — User enters a message

The frontend reads the input:

```javascript
const message = messageInput.value.trim();
```

---

## Step 2 — Message is displayed locally

The frontend immediately displays the user's message.

```javascript
addMessage("user", message);
```

---

## Step 3 — Frontend calls FastAPI

The browser sends:

```http
POST /api/chat
Content-Type: text/plain
```

with the message as the request body.

Example:

```text
What is artificial intelligence?
```

---

## Step 4 — FastAPI receives the request

`main.py` reads the request body:

```python
message = (await request.body()).decode("utf-8").strip()
```

An empty message is rejected.

---

## Step 5 — Controller receives the message

The FastAPI route calls:

```python
chat_controller.chat(message)
```

The controller delegates to:

```python
chat_service.chat(message)
```

---

## Step 6 — ChatService updates history

The user message is added to the conversation history:

```python
self.history.append({
    "role": "user",
    "content": message
})
```

---

## Step 7 — OpenAI request

The service calls the OpenAI Responses API with:

```text
model
system instructions
conversation history
stream=True
```

The model used by the current implementation is:

```text
gpt-4o-mini
```

---

## Step 8 — OpenAI streams the response

The service processes streaming events:

```python
async for event in response:
```

Text deltas are collected and yielded:

```python
yield event.delta
```

---

## Step 9 — FastAPI streams the response

FastAPI wraps the async generator with:

```python
StreamingResponse(...)
```

The browser therefore receives the response progressively.

---

## Step 10 — Browser updates the assistant message

JavaScript reads the response stream:

```javascript
const reader = response.body.getReader();
```

and appends each received chunk:

```javascript
assistantBubble.textContent += chunk;
```

The user sees the answer appearing progressively.

---

# 🧠 Core Python Concepts Demonstrated

This project is intentionally small, but it contains several important Python concepts.

## Classes

The backend uses:

```python
ChatController
ChatService
```

to separate responsibilities.

---

## Dependency Injection

`ChatController` receives a `ChatService` instance instead of creating the service internally.

Conceptually:

```python
chat_service = ChatService()
chat_controller = ChatController(chat_service)
```

This keeps the layers loosely coupled.

---

## Async/Await

The OpenAI request uses asynchronous Python:

```python
async def
await
async for
```

This is particularly useful for network operations such as API calls.

---

## Async Generators

The chatbot uses:

```python
yield
```

to produce response chunks progressively.

This allows the application to stream the model's output rather than waiting for the complete response.

---

# 🌐 API Documentation

## `GET /`

Returns the frontend application.

```text
GET /
```

Open in a browser:

```text
http://localhost:8080/
```

---

## `GET /health`

Health-check endpoint.

```text
GET /health
```

Example response:

```json
{
  "status": "ok"
}
```

---

## `POST /api/chat`

Main chatbot endpoint.

```text
POST /api/chat
```

### Request

Content type:

```text
text/plain
```

Example body:

```text
Hello, how can you help me?
```

### Response

The endpoint returns a streaming plain-text response.

---

# 🧪 Testing the API

After starting the server, you can test the health endpoint:

```bash
curl http://localhost:8080/health
```

Expected:

```json
{"status":"ok"}
```

You can test the chatbot endpoint:

```bash
curl -N -X POST http://localhost:8080/api/chat \
  -H "Content-Type: text/plain" \
  --data "Hello"
```

The `-N` option prevents curl from buffering the streamed response.

---

# 🚀 Installation

## 1. Clone the repository

```bash
git clone <your-repository-url>
cd tomato-support-fastapi
```

---

## 2. Create a virtual environment

macOS/Linux:

```bash
python -m venv .venv
source .venv/bin/activate
```

Windows PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

---

## 3. Install dependencies

```bash
pip install -r requirements.txt
```

Dependencies:

```text
fastapi
uvicorn[standard]
openai
```

---

# 🔐 Environment Configuration

The OpenAI API key must be provided through an environment variable.

## macOS/Linux

```bash
export OPENAI_API_KEY="your_api_key"
```

## Windows PowerShell

```powershell
$env:OPENAI_API_KEY="your_api_key"
```

Then start the server.

### ⚠️ Never commit API keys

Do **not** put your OpenAI key directly into:

```python
chat_service.py
```

or:

```text
index.html
```

Do not upload `.env` files containing secrets to GitHub.

The repository includes a `.gitignore` to help prevent accidental commits of environment files and virtual environments.

---

# ▶️ Running the Application

Start FastAPI with Uvicorn:

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8080
```

Then open:

```text
http://localhost:8080
```

You should see the Tomato Support chat interface.

---

# 📚 FastAPI Interactive Documentation

FastAPI automatically provides API documentation.

After starting the application, visit:

```text
http://localhost:8080/docs
```

You can also access the alternative OpenAPI documentation at:

```text
http://localhost:8080/redoc
```

---

# 🎨 Frontend

The frontend is intentionally kept in a single `index.html` file.

It contains:

```text
HTML
 ├── Header
 ├── Chat messages
 └── Message composer

CSS
 ├── Layout
 ├── Chat bubbles
 ├── Typing animation
 └── Responsive mobile design

JavaScript
 ├── Message creation
 ├── API requests
 ├── Streaming response reader
 ├── Error handling
 └── Enter-key support
```

The frontend uses a relative API path:

```javascript
const API_URL = "/api/chat";
```

Using a relative path allows the frontend and backend to work together without hard-coding a development-only `localhost` URL.

---

# ⚡ Streaming Architecture

One of the main learning goals of this project is understanding LLM streaming.

### Without streaming

```text
User
 ↓
OpenAI
 ↓
[wait]
 ↓
Complete response
 ↓
Browser
```

### With streaming

```text
User
 ↓
OpenAI
 ↓
Chunk 1 ──→ Browser
Chunk 2 ──→ Browser
Chunk 3 ──→ Browser
Chunk 4 ──→ Browser
...
```

The backend uses OpenAI streaming and FastAPI's `StreamingResponse`.

The frontend uses:

```javascript
response.body.getReader()
```

to consume the stream.

This creates the familiar "AI typing" experience.

---

# 🧩 Conversation Memory

The current implementation stores conversation history in:

```python
self.history = []
```

Messages are appended as the conversation progresses.

Example:

```python
[
    {
        "role": "user",
        "content": "Hello"
    },
    {
        "role": "assistant",
        "content": "Hello! How can I help?"
    },
    {
        "role": "user",
        "content": "Explain AI"
    }
]
```

This history is passed to the model for context.

---

# ⚠️ Current Limitations

This project is primarily an **educational/demo application**.

## 1. In-memory conversation history

Conversation history is stored in Python memory.

Therefore:

- Restarting the server clears the history.
- History is not persistent.
- The current design does not provide isolated conversation sessions for multiple users.

A production implementation should use per-user/session conversation storage.

---

## 2. Authentication is not implemented

There is currently no:

- user registration
- login
- JWT authentication
- API-key authentication
- user account system

The API should therefore not be exposed publicly without additional security controls.

---

## 3. Rate limiting is not implemented

There is currently no application-level rate limiting.

A production deployment should consider:

- rate limiting
- abuse prevention
- request quotas
- authentication
- monitoring

---

## 4. Persistent database is not implemented

There is no database in the current project.

Conversation history is held in memory.

---

## 5. Production observability is minimal

The project does not currently include a full:

- logging system
- metrics system
- tracing system
- error-monitoring platform

These would be useful for production deployment.

---

# 🔮 Possible Future Improvements

Potential extensions include:

### Backend

- Add user authentication
- Add persistent conversation storage
- Add PostgreSQL
- Add Redis
- Add per-user sessions
- Add rate limiting
- Add structured logging
- Add automated tests
- Add request validation
- Add centralized exception handling
- Add API versioning

### AI

- Conversation summarization
- Configurable system prompts
- Multiple model selection
- Token/cost tracking
- Retrieval-Augmented Generation (RAG)
- Tool/function calling
- Agent workflows
- Knowledge-base integration

### Frontend

- Markdown rendering
- Code syntax highlighting
- Conversation history sidebar
- New-chat button
- Stop-generation button
- Dark mode
- File upload
- Message regeneration
- Copy response button

### Deployment

- Docker
- CI/CD
- Cloud deployment
- HTTPS
- Environment-based configuration
- Production ASGI workers
- Monitoring

---

# 🛠️ Suggested Production Architecture

A future production version could look like:

```text
                    ┌───────────────┐
                    │    Browser    │
                    └───────┬───────┘
                            │
                            ▼
                    ┌───────────────┐
                    │   FastAPI     │
                    │ API Gateway   │
                    └───────┬───────┘
                            │
              ┌─────────────┴─────────────┐
              ▼                           ▼
       ┌──────────────┐           ┌──────────────┐
       │ Chat Service │           │ Auth Service │
       └──────┬───────┘           └──────────────┘
              │
       ┌──────┴───────┐
       ▼              ▼
┌────────────┐  ┌──────────────┐
│ PostgreSQL │  │    Redis     │
└────────────┘  └──────────────┘
       │
       ▼
┌────────────────┐
│   OpenAI API   │
└────────────────┘
```

That architecture would be considerably more appropriate for a multi-user production system.

---

# 🔒 Security Checklist

Before deploying publicly:

- [ ] Keep `OPENAI_API_KEY` in environment variables
- [ ] Never commit API keys
- [ ] Add authentication
- [ ] Add rate limiting
- [ ] Validate request sizes
- [ ] Add HTTPS
- [ ] Restrict CORS when separate frontend/backend origins are used
- [ ] Add logging and monitoring
- [ ] Add per-user conversation isolation
- [ ] Add production error handling

---

# 🎓 What This Project Teaches

This project is useful for learning the fundamentals of an AI application backend.

You can learn:

### Python

- Classes
- Objects
- `self`
- Async functions
- Awaitables
- Async generators
- Exception handling

### FastAPI

- Application creation
- Routes
- Request handling
- Response handling
- `StreamingResponse`
- Automatic API documentation

### LLM Engineering

- System prompts
- Model APIs
- Conversation context
- Streaming generation
- Token-by-token/chunk-based UX

### Web Development

- HTML
- CSS
- JavaScript
- `fetch()`
- HTTP POST requests
- Streaming HTTP responses
- DOM manipulation

### Software Architecture

- Controllers
- Services
- Dependency injection
- Separation of concerns
- Frontend/backend communication

---

# 📌 Learning Path Through This Project

If you are studying this project, understand it in this order:

```text
1. index.html
      ↓
2. JavaScript fetch()
      ↓
3. FastAPI /api/chat
      ↓
4. ChatController
      ↓
5. ChatService
      ↓
6. OpenAI API
      ↓
7. StreamingResponse
      ↓
8. Browser stream reader
      ↓
9. Conversation history
```

The most important concepts to understand deeply are:

```text
async / await
       +
async for
       +
yield
       +
stream=True
       +
StreamingResponse
       +
response.body.getReader()
```

Together, these concepts create the application's real-time AI response pipeline.

---

# 📜 License

This project can be used as an educational reference. Add a specific open-source license such as MIT if you want to formally grant reuse and redistribution permissions.

---

# 👨‍💻 Project

**Project Name:** Tomato Support — FastAPI

**Repository Name:**

```text
tomato-support-fastapi
```

**Primary Technologies:**

```text
Python
FastAPI
OpenAI API
Uvicorn
HTML
CSS
JavaScript
```

---

## ⭐ Summary

Tomato Support is a compact end-to-end AI chatbot demonstrating how a browser application can communicate with a FastAPI backend, pass conversation context to an OpenAI model, stream the generated response through the backend, and render the response progressively in the browser.

It is intentionally simple enough to study while containing the core building blocks used in larger AI-powered applications.
