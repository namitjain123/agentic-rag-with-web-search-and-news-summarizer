from pydantic import BaseModel, Field
from typing import Optional, List

class ChatRequest(BaseModel):
    provider: str
    model: str
    api_key: str = Field(..., min_length=1)
    usecase: str
    thread_id: Optional[str] = None
    message: str
    tavily_api_key: Optional[str] = None

class ChatResponse(BaseModel):
    thread_id: str
    response: str

class ProviderResponse(BaseModel):
    providers: List[str]

class ModelResponse(BaseModel):
    models: List[str]

class UsecaseResponse(BaseModel):
    usecases: List[str]

    
