# from fastapi import FastAPI
# from pydantic import BaseModel
# from agents import agent
# app=FastAPI(title="Support Assistant(AI Based)")

# class ChatResponse(BaseModel):
#     reply:str

# class ChatRequest(BaseModel):
#     message:str

# @app.router("/chat",response_model=ChatResponse)
# async def chat(req:ChatRequest):
#     response=agent.run(req.message)
#     return ChatResponse(reply=response)

# # if __name__=="__main__":
# #     import uvicorn
# #     uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)