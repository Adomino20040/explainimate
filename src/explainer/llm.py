from groq import Groq
import os
from dotenv import load_dotenv
load_dotenv()

client = Groq(api_key= os.getenv("LLM_API_KEY"))
DEFAULT_MODEL = "openai/gpt-oss-120b"

def prompt(messages_history, llm_model=DEFAULT_MODEL):
    chat_completion = client.chat.completions.create(
        messages=[messages_history[0]] + messages_history[1:][-6:],
        model=llm_model,
    )
    return chat_completion.choices[0].message.content




