from openai import OpenAI

print("AI Chatbot started!")

# Replace this with your real API key
api_key = "YOUR_API_KEY_HERE"

client = OpenAI(api_key=api_key)


def get_response(message):
    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {"role": "system", "content": "You are a helpful AI assistant."},
            {"role": "user", "content": message}
        ]
    )

    return response.choices[0].message.content


while True:
    user_message = input("You: ")

    if user_message.lower() == "bye":
        print("Bot: Goodbye!")
        break

    response = get_response(user_message)

    print("Bot:", response)

     
