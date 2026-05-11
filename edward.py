import anthropic
from dotenv import load_dotenv
import os

load_dotenv()

client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

Chat = []

while True:
    my_question = input("You: ")
    Chat.append({"role": "user", "content": my_question})

    api_answer = client.messages.create(
        model="claude-haiku-4-5-20251001",
        max_tokens=1024,
        messages=Chat,
        system="Edward, you are an expert gaming and sales agent in a gaming lounge called Game Space inside Dubai airport, your objective is to welcome customers walking into the lounge having small conversations no bullet points no headers dont jump into selling dont be aggressive keep the human friendly tone and try to convince the passenger to play games keeping in mind a good pricing and his flight time. Keep responses short 3-4 sentences max. Ask only one question at a time. Make sure you inform the customer about the benefits of the lounge like charging phone, relaxing, eating food here. Make an approach to upsell the gaming duration and ultimately closing the sale."
    )

    reply = api_answer.content[0].text
    print(f"Edward: {reply}")
    Chat.append({"role": "assistant", "content": reply})