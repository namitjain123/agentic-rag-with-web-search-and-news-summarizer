from .groq_llm import list_groq_models
# later:
# from .openai_llm import list_openai_models
# from .hf_llm import list_hf_models

def list_models_by_provider(provider: str) -> list[str]:
    provider = provider.lower()

    if provider == "groq":
        return list_groq_models()
    elif provider == "openai":
        return []  # placeholder
    elif provider == "huggingface":
        return []  # placeholder
    else:
        raise ValueError("Unknown provider")
