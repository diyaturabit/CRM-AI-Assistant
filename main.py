
from fastapi import FastAPI, BackgroundTasks
from pydantic import BaseModel
from conversation.ticket_handler import handle_user_input

app = FastAPI(title="Static Ticket Assistant")

BACKEND_URL = "http://192.168.1.70:8000/sync_tickets/create_tickets"

class ChatRequest(BaseModel):
    message: str

class ChatResponse(BaseModel):
    reply: str
    
@app.post("/chat", response_model=ChatResponse)
async def chat(req: ChatRequest, background_tasks: BackgroundTasks):
    print("💬 Chat endpoint hit with:", req.message)

    # ✅ FastAPI-safe background execution
    background_tasks.add_task(handle_user_input, req.message)

    return ChatResponse(
        reply="✅ Ticket details captured. Creating ticket now."
    )
if __name__=="__main__":
    import uvicorn
    uvicorn.run("main:app", host="192.168.1.70", port=5000, reload=True)