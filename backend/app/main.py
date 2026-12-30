
from app.services.ollama_service import (
    check_connection,
    generate_response
)


def start_application():

    print("\n" + "=" * 55)
    print("          LOCAL DOCUMENT AI ASSISTANT")
    print("=" * 55)

    # Check Ollama connection
    connected, message = check_connection()

    print(f"\n[STATUS] {message}")

    if not connected:
        print("\nPlease check your Ollama installation.")
        return

    print("[STATUS] Qwen2.5 7B is ready.")

    print("\nType 'exit' to quit.")
    print("-" * 55)

    # Interactive terminal chat
    while True:

        question = input("\nYou: ").strip()

        if question.lower() in ["exit", "quit"]:
            print("\nClosing Local Document AI Assistant.")
            break

        if not question:
            print("Please enter a question.")
            continue

        print("\nAI is thinking...\n")

        try:
            answer = generate_response(question)

            print("AI:", answer)

        except RuntimeError as error:
            print(f"\n[ERROR] {error}")


if __name__ == "__main__":
    start_application()
