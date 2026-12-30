from pydantic import BaseModel,Field


class KnowledgeResponse(BaseModel): 

    answer  : str = Field(description="a clear answer to the users question..")

    sources : list[str] = Field(description="List of supporting identifiers of filenames ")

    found : bool = Field(description="whether sufficent  information was found.")



