from langchain_groq import ChatGroq


from  app.core.config import settings


def get_groq_model() -> ChatGroq:
    """
    create and return a configured Groq chat model.
    """

    if not settings.GROQ_API_KEY:
        raise ValueError("GROQ_API_KEY is not configured.")

    return ChatGroq(
        model=settings.GROQ_MODEL,
        api_key=settings.GROQ_API_KEY.get_secret_value(),
        temperature=0,
        timeout=30,
        max_retries=2,
    )