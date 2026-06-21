from src.chatbot import SyracuseRentalChatbot


def main():
    bot = SyracuseRentalChatbot()
    print("Syracuse Rental Check Chatbot")
    print("Type 'help' for examples or 'exit' to quit.\n")
    while True:
        query = input("You: ").strip()
        if query.lower() in {"exit", "quit"}:
            print("Bot: Goodbye.")
            break
        print("\nBot:")
        print(bot.answer(query))
        print("-" * 72)


if __name__ == "__main__":
    main()
