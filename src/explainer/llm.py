from openai import OpenAI
import os
from dotenv import load_dotenv
load_dotenv()

client = OpenAI(
    api_key=os.getenv("LLM_API_KEY"),
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
)

DEFAULT_MODEL = "gemini-3.8-flash"

def prompt(messages_history, llm_model=DEFAULT_MODEL):
    chat_completion = client.chat.completions.create(
        messages=[messages_history[0]] + messages_history[1:][-6:],
        model=llm_model,
    )
    return chat_completion.choices[0].message.content




