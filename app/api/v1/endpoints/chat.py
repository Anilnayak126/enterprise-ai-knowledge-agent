from fastapi import APIRouter,HTTPException

from app.schemas.chat import ChatRequest
from app.schemas.knowledge_response import KnowledgeResponse
from app.services.chat_services import generate_knowledge_response



router = APIRouter()

@router.post(
    "/chat",
    response_model=KnowledgeResponse,
    tags=["chat"]
)
def chat(request : ChatRequest ):

    try:
        response = generate_knowledge_response(
            question=request.question
        )
        return response

    except ValueError as exc:
        raise HTTPException(
            status_code=503,
            detail=str(exc),
        ) from exc

    except Exception as exc:
        raise HTTPException(
            status_code=502,
            detail="The ai  could not generate a response"
        )
