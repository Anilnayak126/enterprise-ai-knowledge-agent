from pydantic import BaseModel,ConfigDict,Field



class ChatRequest(BaseModel):

    model_config = ConfigDict(str_strip_whitespace=True)

    question : str = Field(
        min_length=1,
        max_length=4000,
        description="The employee's question for the knowledge assistant.",

    )
