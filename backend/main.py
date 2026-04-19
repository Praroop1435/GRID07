from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from backend.models import RouteRequest, RouteResponse, GenerateRequest, GenerateResponse, DefendRequest, DefendResponse
from backend.phase1_router import router as _router
from backend.phase2_content_engine import run_content_engine
from backend.phase3_combat_engine import generate_defense_reply
from backend.personas import PERSONAS
from backend.database import log_execution, get_logs

app = FastAPI(title="Cognitive Routing & RAG Platform", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/api/health")
def health():
    return {"status": "ok"}

@app.get("/api/personas")
def list_personas():
    return PERSONAS

@app.post("/route", response_model=RouteResponse)
def route_post(req: RouteRequest):
    try:
        matches = _router.route_post_to_bots(req.post_content)
        log_execution("Phase 1", req.model_dump(), {"matches": matches})
        return RouteResponse(matches=matches)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/generate-post", response_model=GenerateResponse)
def generate_post(req: GenerateRequest):
    if req.bot_id not in PERSONAS:
        raise HTTPException(status_code=404, detail="Bot persona not found")
        
    try:
        persona = PERSONAS[req.bot_id]
        result = run_content_engine(req.bot_id, persona)
        log_execution("Phase 2", req.model_dump(), result)
        return GenerateResponse(**result)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/defense-reply", response_model=DefendResponse)
def defend_post(req: DefendRequest):
    if req.bot_id not in PERSONAS:
        raise HTTPException(status_code=404, detail="Bot persona not found")
        
    try:
        persona = PERSONAS[req.bot_id]
        result = generate_defense_reply(
            bot_persona=persona,
            parent_post=req.parent_post,
            comment_history=req.comment_history,
            human_reply=req.human_reply
        )
        log_execution("Phase 3", req.model_dump(), result.model_dump())
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/logs")
def fetch_logs():
    return get_logs()
