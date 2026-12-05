from role import SYSTEM_PROMPT
from pipeline import generate
import os

def main():
    print("Describe what function you would like to see illustrated. \n")

    chat_history = [
        {
        "role": "system",
        "content": SYSTEM_PROMPT
    }]


    while True:
        user_text = input("You: ")

        # Exit condition
        if user_text.strip().lower() in ["quit", "exit"]:
            print("Goodbye!")
            break

        # Append user message to chat history

        chat_history.append({"role" : "user", "content": user_text})

        success, result = generate(chat_history)

        if success:
            print("Done! Video saved at:", result)
            os.startfile(os.path.abspath(result))
        else:
            print("Sorry, I couldn't make this one work after 3 tries.")    




if __name__ == "__main__":
    main()



