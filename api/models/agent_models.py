from pydantic import BaseModel
from typing import Dict, Any

class AgentRequest(BaseModel):
    agent_type: str
    input_data: Dict[str, Any]

class AgentResponse(BaseModel):
    result: Any
    confidence: float
    reasoning: str