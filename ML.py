import os
from google import genai

api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    print("API key not found. Set GEMINI_API_KEY first.")
    raise SystemExit

client = genai.Client(api_key=api_key)
chat = client.chats.create(model="gemini-3.8-flash")

print("Chatbot ready. Type 'quit' to exit.")
while True:
    user = input("You: ").strip()
    if user.lower() in ("quit", "exit"):
        break
    if not user:
        continue
    try:
        reply = chat.send_message(user)
        print("Bot:", reply.text)
    except Exception as e:
        print("Error:", e)