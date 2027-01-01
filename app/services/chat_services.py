from langchain_core.prompts import ChatPromptTemplate

from app.integrations.llm.factory import get_llm_models
from app.schemas.knowledge_response import KnowledgeResponse

async def generate_knowledge_response(question : str) -> KnowledgeResponse:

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

    response = await chain.ainvoke({
        "question" : question
    })

    return response



async def  stream_knowledge_response(question : str):

    """ Stream an AI generated response for an employee question.."""

    model = get_llm_models()

    prompt = ChatPromptTemplate.from_messages(
        [("system",
             """
                You are an enterprise knowledge assistant.

                Answer the user's question clearly and accurately.

                Do not invent company policies or document sources.
                If you do not know the answer, clearly say so.
                """),
                ("human","{question}")]
    )

    chain = prompt | model

    async for chunk in chain.astream(
        {"question" : question}
    ):
        if chunk.content:
            yield chunk.content


async def batch_knowledge_processing(questions : list[str]) -> list[str]:

    """
    Generate AI response for multiple  employee questions
    """

    model = get_llm_models()

    prompt = ChatPromptTemplate.from_messages(
        [( "system",
                """
                You are an enterprise knowledge assistant.

                Answer the employee's question clearly and accurately.
                Do not invent company policies or information.
                If you do not know the answer, clearly say so.
                """),
                ("human","{question}")
                ]
    )


    chain = prompt | model

    inputs = [
        {"question" : question} for question in questions
    ]

    responses = await chain.abatch(
        inputs,
        config={"max_concurrency": 3}

    )

    return [
        response.content for response in responses
    ]


async def batch_knowledge_response_as_completed(questions : list[str]) -> list[str] :
    """return batch  responses  as individual  tasks complete"""

    model = get_llm_models()

    prompt = ChatPromptTemplate.from_messages(
        [("system",
               """
                You are an enterprise knowledge assistant.
                Answer clearly and accurately.
                Do not invent company policies or information.
                """),
         ("human","{question}")]
    )

    chain = prompt | model

    inputs = [
        {"question" : question} for question in questions

    ]

    async  for index,response in chain.abatch_as_completed(
        inputs,
        config={"max_concurrency": 3}
    ):
        yield {
            "index" : index,
            "question" :questions[index],
            "answer" : response.content,
        }