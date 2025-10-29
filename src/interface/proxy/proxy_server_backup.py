# Add this after line 31 (after client = openai.OpenAI...)
async def startup_ping():
    """Single ping to ChatGPT on startup only"""
    try:
        print("[STARTUP] Testing ChatGPT connection...")
        response = client.chat.completions.create(
            model=OPENAI_MODEL,
            messages=[{
                "role": "user", 
                "content": "This is a startup ping to ChatGPT. Please state your model name and confirm you are receiving this message."
            }],
            max_tokens=50,
            temperature=0.1
        )
        
        ping_response = response.choices[0].message.content
        print(f"[STARTUP] ChatGPT Response: {ping_response}")
        return True
        
    except Exception as e:
        print(f"[STARTUP] ChatGPT ping failed: {e}")
        return False

# Modify the startup_event function (around line 98):

async def single_startup_ping():
    """Single ping to ChatGPT on startup only"""
    try:
        response = client.chat.completions.create(
            model=OPENAI_MODEL,
            messages=[{
                "role": "user", 
                "content": "This is a startup ping to ChatGPT. Please state your model name and confirm you are receiving this message."
            }],
            max_tokens=50,
            temperature=0.1
        )
        
        ping_response = response.choices[0].message.content
        print(f"[STARTUP] ChatGPT Ping Response: {ping_response}")
        return {"success": True, "response": ping_response}
        
    except Exception as e:
        print(f"[STARTUP] ChatGPT ping failed: {e}")
        return {"success": False, "error": str(e)}
@app.on_event("startup")
async def startup_event():
    load_sessions()
    # Single startup ping to ChatGPT
    if OPENAI_API_KEY and OPENAI_API_KEY != "sk-PLACEHOLDER":
        ping_result = await single_startup_ping()
        if ping_result["success"]:
            print("[STARTUP] ChatGPT connection confirmed")
        else:
            print("[STARTUP] ChatGPT not available")
    # Add single startup ping
    await startup_ping()

# Add request logging to the gpt_chat function (around line 114):
@app.post("/gpt/chat")
async def gpt_chat(request: ChatRequest):
    """
    Proxy ChatGPT requests with session persistence
    """
    # Add this logging line at the start
    print(f"[REQUEST] ChatGPT request received for session: {request.session}")
    
    # ... rest of the existing function stays the same



