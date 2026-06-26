import google.generativeai as genai

# Add your Gemini API Key here
genai.configure(
    api_key="YOUR_API_KEY"
)

model = genai.GenerativeModel("gemini-2.5-flash")

chat = model.start_chat(history=[])

print("=== Gemini AI Chatbot ===")
print("Type 'exit' to stop\n")

while True:
    user = input("You: ")

    if user.lower() == "exit":
        print("Chat ended.")
        break

    response = chat.send_message(user)

    print("Bot:", response.text)