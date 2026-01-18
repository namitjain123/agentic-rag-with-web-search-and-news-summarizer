from langchain_groq import ChatGroq

def get_groq_llm(model: str, api_key: str, temperature: float = 0.2) -> ChatGroq:
    """
    Creates a Groq chat model that LangChain/LangGraph can call.

    model: e.g. "llama3-8b-8192"
    api_key: Groq API key from UI or env
    temperature: controls randomness (lower = more deterministic)
    """
    if not api_key:
        raise ValueError("Groq API key is missing")

    return ChatGroq(
        groq_api_key=api_key,
        model_name=model,
        temperature=temperature,
    )
