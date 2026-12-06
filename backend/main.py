
from fastapi import FastAPI
from pydantic import BaseModel

# 1. Create FastAPI application
app = FastAPI(
    title="AI IT Service Desk API",
    description="Backend API for IT Service Desk Assistant",
    version="1.0.0"
)


# 2. Define the incoming request structure
class ChatRequest(BaseModel):
    message: str
    user_id: str = "employee001"


# 3. Define the outgoing response structure
class ChatResponse(BaseModel):
    response: str
    status: str


# 4. Health check endpoint
@app.get("/health")
def health_check():

    return {
        "status": "healthy",
        "application": "AI IT Service Desk"
    }


# 5. Chat endpoint
@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):

    user_message = request.message

    # Temporary response.
    # Later this will invoke our MAF agent.

    answer = (
        f"I received your IT support request: "
        f"{user_message}. "
        f"Our AI Service Desk will investigate."
    )

    return ChatResponse(
        response=answer,
        status="success"
    )
