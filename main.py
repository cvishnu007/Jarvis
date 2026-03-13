from llm import ask_llm
import time
from halo import Halo

def slow_print(text,delay=0.02):
    for char in text:
        print(char,end='',flush=True)
        time.sleep(delay)
    print()

print("Local Assistant Ready")

history = []

while True:

    user = input("You > ")

    if user == "exit":
        break
    history.append(f"User : {user}")

    spinner = Halo(text="Thinking...", spinner="dots")
    spinner.start()

    prompt = "\n".join(history)

    reply = ask_llm(prompt)

    spinner.stop()
    
    history.append(f"Assistant: {reply}")

    slow_print("Assistant > " + reply)