from langchain.messages import HumanMessage,SystemMessage

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from app.integrations.llm.providers.groq import get_groq_model

def main() -> None: 

    model = get_groq_model() 

    '''messaage = [
        SystemMessage(
            content="You are a helpful Python backend engineering assistant. "
                "Explain technical concepts clearly using simple language."
        ),
        HumanMessage(
            content="What is FastAPI? Explain in three sentences."
        ),

    ]'''

    prompt = ChatPromptTemplate.from_messages(
       [ ("system","You are a helpful {role} assistant"),
        ("human","{question}")
]
    )





   


    chain = prompt | model | StrOutputParser()

    response = chain.invoke({
        "role" : "HR",
        "question": "Explain the leave "
    })

    print(response)


if __name__ == "__main__": 
    main()

    