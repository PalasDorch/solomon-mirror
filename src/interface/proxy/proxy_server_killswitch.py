"""
GPT Proxy Server - KILL SWITCH VERSION
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
import os
from dotenv import load_dotenv

load_dotenv()
app = FastAPI(title="GPT Proxy - KILL SWITCH", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class Message(BaseModel):
    role: str
    content: str

class ChatRequest(BaseModel):
    session: Optional[str] = "solomon"
    messages: List[Message]

@app.get("/health")
async def health():
    return {"ok": True, "service": "gpt-proxy-killswitch"}

@app.get("/health/local")
async def local_health():
    return {"ok": True, "service": "gpt-proxy-killswitch"}

@app.post("/gpt/chat")
async def gpt_chat_blocked(request: ChatRequest):
    print(f"[BLOCKED] Chat request from session: {request.session}")
    print(f"[BLOCKED] Message count: {len(request.messages)}")
    if request.messages:
        print(f"[BLOCKED] First message: {request.messages[0].content[:100]}")
    raise HTTPException(status_code=503, detail="Chat endpoint disabled - spam prevention")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8601, log_level="info")
