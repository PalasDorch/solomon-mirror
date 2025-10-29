}")


@app.get("/gpt/sessions")
async def list_sessions():
    """List all sessions and their message counts"""
    counts = {sid: len(msgs) for sid, msgs in SESSIONS.items()}
    return {
        "sessions": list(SESSIONS.keys()),
        "counts": counts
    }


@app.post("/gpt/session/reset")
async def reset_session(request: SessionResetRequest):
    """Reset a session (clear all messages)"""
    session_id = request.session or "solomon"

    if session_id in SESSIONS:
        SESSIONS[session_id] = []
        save_sessions()
        return {"status": "reset", "session": session_id}
    else:
        return {"status": "not_found", "session": session_id}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=PROXY_PORT, log_level="info")


