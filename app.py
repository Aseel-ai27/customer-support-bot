import gradio as gr
from google import genai
from google.genai import types

client = genai.Client(api_key="my_key")

chat = client.chats.create(
    model="gemini-2.5-flash",
    config=types.GenerateContentConfig(
        system_instruction="أنت موظف خدمة عملاء ذكي وودود، تتذكر تفاصيل المحادثة وتجيب باختصار ووضوح."
    )
)

def chat_bot(message, history):
    response = chat.send_message(message)
    return response.text

app = gr.ChatInterface(
    fn=chat_bot,
    title="مساعد خدمة العملاء الذكي"
)

app.launch()
كود خدمة العملاء 
