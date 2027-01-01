from app.services.chat_services import generate_knowledge_response


def main() -> None:

    response = generate_knowledge_response(
        question="What is database connection pooling?"
    )

    print("\nStructured AI response:")
    print(response)

    print("\nAnswer:")
    print(response.answer)

    print("\nSources:")
    print(response.sources)

    print("\nFound:")
    print(response.found)

    print("\nResponse type:")
    print(type(response))


if __name__ == "__main__":
    main()