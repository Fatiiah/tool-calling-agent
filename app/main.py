from app.agent import run_agent


def main():

    print("AI Tool-Calling Agent")
    print("Type 'exit' to stop.\n")

    while True:

        question = input("You: ")

        if question.lower() == "exit":
            print("Goodbye!")
            break

        try:
            response = run_agent(question)

            print(f"\nAssistant: {response}\n")

        except Exception as error:
            print(f"An unexpected error occurred: {error}")


if __name__ == "__main__":
    main()
