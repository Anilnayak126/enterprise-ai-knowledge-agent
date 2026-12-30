from langchain_core.language_models import  BaseChatModel

from app.core.config import settings
from app.integrations.llm.providers.groq import get_groq_model


def get_llm_models() -> BaseChatModel:
    """
    Return the configured LLM provider
    """


    provider = settings.LLM_PROVIDER.lower()

    if provider == 'groq':
        return get_groq_model()

    raise ValueError(
        f"Unsupported LLM provider {provider}"
    )