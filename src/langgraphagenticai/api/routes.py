from fastapi import APIRouter, HTTPException
from .schemas import (
    ChatRequest, ChatResponse,
    ProviderResponse, ModelResponse, UsecaseResponse
)
from src.langgraphagenticai.LLMS.registry import list_models_by_provider

import uuid

from .services import run_usecase_graph



router = APIRouter(prefix="/api")

# ✅ Step 1: hardcode first (later you connect to your LLMS/ folder)
PROVIDERS = ["groq", "openai", "huggingface"]

USECASES = ["basic_chatbot","web_search_chatbot"]


@router.get("/llms", response_model=ProviderResponse)
def get_providers():
    return {"providers": PROVIDERS}


@router.get("/models", response_model=ModelResponse)
def get_models(provider: str):
    try:
        models = list_models_by_provider(provider)
        return {"models": models}
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.get("/usecases", response_model=UsecaseResponse)
def get_usecases():
    return {"usecases": USECASES}


@router.post("/chat", response_model=ChatResponse)
def chat(req: ChatRequest):
    """
    This is where we will call LangGraph.
    For now: return a dummy response so frontend integration works first.
    Then we replace with your real graph invocation.
    """

    
    thread_id, response_text = run_usecase_graph(
    provider=req.provider,
    model=req.model,
    api_key=req.api_key or "",
    usecase=req.usecase,
    thread_id=req.thread_id,
    message=req.message,
    tavily_api_key=req.tavily_api_key
)
    
    print("CHAT REQUEST:", req)
    print("RESPONSE TEXT:", response_text)
    print("RETURNED THREAD_ID:", thread_id)

    return {"thread_id": thread_id, "response": response_text}
