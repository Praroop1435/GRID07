from pydantic import BaseModel
from typing import List, Optional

# Phase 1 Models
class RouteRequest(BaseModel):
    post_content: str

class RouteResponse(BaseModel):
    matches: List[str]

# Phase 2 Models
class GenerateRequest(BaseModel):
    bot_id: str

class GenerateResponse(BaseModel):
    bot_id: str
    topic: str
    post_content: str

# Phase 3 Models
class DefendRequest(BaseModel):
    bot_id: str
    parent_post: str
    comment_history: List[str]
    human_reply: str

class DefendResponse(BaseModel):
    reply: str
    injection_detected: bool
