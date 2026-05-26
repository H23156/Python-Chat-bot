from openai import OpenAI

# Aapki provide ki hui Groq API Key
client = OpenAI(
    base_url="https://api.groq.com/openai/v1",
    api_key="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"
)

# Chat history ko store karne ke liye list
messages = [
    {"role": "system", "content": "You are a friendly girl. Keep your responses short and natural."}
]

print("--- Chatbot Active! (Type 'exit' to stop) ---")

while True:
    # User se input lena
    user_input = input("You: ")

    # Exit condition
    if user_input.lower() in ["exit", "quit", "bye"]:
        print("AI: Allah Hafiz! Phir baat hogi.")
        break

    # User ka message history mein add karna
    messages.append({"role": "user", "content": user_input})

    try:
        # AI se response generate karwana
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=messages
        )

        ai_reply = response.choices[0].message.content
        print(f"AI: {ai_reply}")

        # AI ka reply history mein add karna takay usay context yaad rahe
        messages.append({"role": "assistant", "content": ai_reply})

    except Exception as e:
        print(f"Kuch error aya hai: {e}")
        break