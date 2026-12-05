from llm import prompt
from role import FIX_PROMPT
from extract import extract_code
from render import render


def generate(chat_history):
    ans = prompt(chat_history)
    chat_history.append({"role": "assistant", "content": ans})

    for attempt in range(3):
        code = extract_code(ans)
        success, result = render(code)

        if success:
            break

        if attempt < 2:
            fix_message = FIX_PROMPT.format(error=result)
            chat_history.append({"role": "user", "content": fix_message})
            ans = prompt(chat_history)
            chat_history.append({"role": "assistant", "content": ans})

    return success, result
