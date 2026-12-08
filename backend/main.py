
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from agents.it_support_agent import get_it_support_response

app = FastAPI(
    title="AI IT Service Desk API",
    description="Backend API for IT Service Desk Assistant",
    version="1.0.0"
)

class ChatRequest(BaseModel):
    message: str
    user_id: str = "employee001"

class ChatResponse(BaseModel):
    response: str
    status: str

@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": "AI IT Service Desk"
    }

@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):

    try:
        answer = await get_it_support_response(request.message)

        return ChatResponse(
            response=answer,
            status="success"
        )

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Agent execution failed: {str(e)}"
        )