"""Terminal-based AI chatbot configured as a Python tutor."""

from ollama_client import OllamaError, get_ai_response


def main():
    messages = [
        {
            "role": "system",
            "content": "You are a helpful Python tutor. Explain concepts simply and give practical examples.",
        }
    ]

    print("🤖 AI Chatbot")
    print("Type 'exit' to quit.\n")

    while True:
        try:
            user_message = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            break

        if user_message.lower() == "exit":
            print("Goodbye!")
            break
        if not user_message:
            continue

        messages.append({"role": "user", "content": user_message})
        try:
            ai_message = get_ai_response(messages)
        except OllamaError as exc:
            messages.pop()  # Do not retain a failed turn in the conversation.
            print(f"Error: {exc}\n")
            continue

        messages.append({"role": "assistant", "content": ai_message})
        print("AI:", ai_message)
        print()


if __name__ == "__main__":
    main()
