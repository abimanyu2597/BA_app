from langchain_groq import ChatGroq
from src.config import AppConfig, get_groq_api_key


def build_llm(config: AppConfig) -> ChatGroq:
    get_groq_api_key()

    return ChatGroq(
        model=config.default_model,
        temperature=config.temperature,
        max_tokens=config.max_tokens,
    )
