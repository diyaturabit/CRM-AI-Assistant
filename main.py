
# from fastapi import FastAPI, BackgroundTasks
# from pydantic import BaseModel
# from conversation.ticket_handler import handle_user_input

# app = FastAPI(title="Static Ticket Assistant")

# BACKEND_URL = "http://192.168.1.70:8000/sync_tickets/create_tickets"

# class ChatRequest(BaseModel):
#     message: str

# class ChatResponse(BaseModel):
#     reply: str
    
# @app.post("/chat", response_model=ChatResponse)
# async def chat(req: ChatRequest, background_tasks: BackgroundTasks):
#     print("💬 Chat endpoint hit with:", req.message)

#     # ✅ FastAPI-safe background execution
#     background_tasks.add_task(handle_user_input, req.message)

#     return ChatResponse(
#         reply="✅ Ticket details captured. Creating ticket now."
#     )

# # @app.post("/chat", response_model=ChatResponse)
# # async def chat(req: ChatRequest):
# #     print("💬 Chat endpoint hit with:", req.message)

# #     reply = await handle_user_input(req.message)

# #     return ChatResponse(reply=reply)
    

# if __name__=="__main__":
#     import uvicorn
#     uvicorn.run("main:app", host="192.168.1.70", port=5001)


# main.py
from fastapi import FastAPI, BackgroundTasks
from pydantic import BaseModel
from tools.ticket_tools import create_ticket_tool  
from conversation.ticket_handler import handle_user_input
app = FastAPI(title="Ticket Assistant")

class ChatRequest(BaseModel):
    message: str

class ChatResponse(BaseModel):
    reply: str

@app.post("/chat", response_model=ChatResponse)
async def chat(req: ChatRequest, background_tasks: BackgroundTasks):
    # ✅ Run ticket creation in background
    reply = await handle_user_input(req.message)
    # background_tasks.add_task(create_ticket_tool, req.message)

    # ✅ Respond immediately so Streamlit sees success
    return ChatResponse(
        reply=reply
    )

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="192.168.1.70", port=5001, reload=True)
