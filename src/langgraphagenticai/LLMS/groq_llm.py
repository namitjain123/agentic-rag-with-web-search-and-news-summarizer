from langchain_groq import ChatGroq

GROQ_MODELS = [
    "openai/gpt-oss-120b",
    # add more Groq-supported models here
]
def list_groq_models() -> list[str]:
    return GROQ_MODELS


def get_groq_llm(model: str, api_key: str):
    if model not in GROQ_MODELS:
        raise ValueError(f"Model {model} not supported by Groq")

    return ChatGroq(
        model=model,
        api_key=api_key,
        temperature=0.7
    )
