import json

from fastapi import APIRouter,HTTPException
from fastapi.responses import StreamingResponse


from app.schemas.chat import ChatRequest
from app.schemas.knowledge_response import KnowledgeResponse
from app.schemas.batch_chat import BatchChatRequest

from app.services.chat_services import generate_knowledge_response,stream_knowledge_response,batch_knowledge_processing,batch_knowledge_response_as_completed



router = APIRouter()

@router.post(
    "/chat",
    response_model=KnowledgeResponse,
    tags=["chat"]
)
async def chat(request : ChatRequest ):

    try:
        response = await generate_knowledge_response(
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


@router.post("/chat/stream",tags=["chat"])
async def chat_stream(request : ChatRequest):

    return StreamingResponse(
        stream_knowledge_response(
            question=request.question
        ),
        media_type="text/plain"
    )


@router.post(
    "/chat/batch/stream",
    tags=["chat"],
)
async def chat_batch_stream(request: BatchChatRequest):

    async def event_generator():

        async for result in batch_knowledge_response_as_completed(
            questions=request.questions
        ):

            yield f"data: {json.dumps(result)}\n\n"

        yield "event: done\ndata: {}\n\n"

    return StreamingResponse(
        event_generator(),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "X-Accel-Buffering": "no",
        },
    )