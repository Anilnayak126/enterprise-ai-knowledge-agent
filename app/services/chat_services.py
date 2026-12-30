from langchain_core.prompts import ChatPromptTemplate

from app.integrations.llm.factory import get_llm_models
from app.schemas.knowledge_response import KnowledgeResponse

def generate_knowledge_response(question : str) -> KnowledgeResponse:

    """ Generate a structured   response for an employee question"""

    model = get_llm_models()

    structured_model = model.with_structured_output(
        KnowledgeResponse
    )

    prompt = ChatPromptTemplate.from_messages(

        [
            ("system" ,
              """
            You are an enterprise knowledge assistant.

            Answer the user's question clearly and accurately.

            Follow these rules:
            1. Do not invent company policies or document sources.
            2. If the question cannot be answered reliably,
               set found to false.
            3. Only include sources that were actually provided
               as supporting context.
            4. If no supporting documents are provided,
               return an empty sources list.
            """),

            "human", "{question}"

        ]

    )


    chain = prompt | structured_model

    response = chain.invoke({
        "question" : question
    })

    return response
