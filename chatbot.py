def chatbot():
    print("Chatbot: Welcome to ABC Store Customer Support!")
    print("Type 'bye' to exit.\n")

    while True:
        user = input("You: ").lower()

        if user in ["hello", "hi"]:
            print("Bot: Hello! How can I assist you today?")

        elif "product" in user:
            print("Bot: We offer electronics, clothing, and accessories.")

        elif "price" in user:
            print("Bot: Prices vary by product. Please specify the item.")

        elif "order" in user:
            print("Bot: You can place an order through our website or app.")

        elif "track" in user:
            print("Bot: Please enter your order ID on our website to track your order.")

        elif "delivery" in user:
            print("Bot: Delivery usually takes 3–5 business days.")

        elif "return" in user:
            print("Bot: You can return products within 7 days of delivery.")

        elif "refund" in user:
            print("Bot: Refunds are processed within 5–7 working days.")

        elif "contact" in user:
            print("Bot: You can contact us at support@abcstore.com")

        elif "thank" in user:
            print("Bot: You're welcome! 😊")

        elif user == "bye":
            print("Bot: Thank you for visiting ABC Store. Have a great day!")
            break

        else:
            print("Bot: Sorry, I didn’t understand. Please try again.")


# Run chatbot
chatbot()