from pydantic import BaseModel,Field


class BatchChatRequest(BaseModel):

    questions: list[str] = Field(
        min_length=1,
        max_length=10,
        description="List of employess questions."
    )
