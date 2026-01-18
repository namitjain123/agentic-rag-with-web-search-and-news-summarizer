from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .routes import router
from .settings import settings

app = FastAPI(title="LangGraph Agentic API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router)

@app.get("/")
def health():
    return {"status": "ok"}
