import pyautogui
import time
import pyperclip
from openai import OpenAI

pyautogui.PAUSE = 0 

client = OpenAI(
    api_key="AIzaSyBpQoift-LKZjMzS1Pp2LazLJbNL5IXdxE",
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

def is_last_sender(chat_log, sendername="Ansh Jain"):
    messages = chat_log.strip().split("/2025] ")[-1]
    if sendername in messages:
        return True
    return False

# focus once
pyautogui.click(1237, 1054)
time.sleep(1)  # wait for 1 sec to ensure click is registered

while True:
    # --- DRAG SELECTION ---
    # --- DRAG SELECTION ---
    pyautogui.moveTo(670, 238)                  # move to start
    pyautogui.mouseDown()                       # hold mouse button
    pyautogui.moveTo(1008, 953, duration=1.0)   # drag to end
    pyautogui.mouseUp()                         # release mouse
    time.sleep(0.5)  # give some time to turn off chat if needed


    # copy selection
    pyautogui.hotkey('ctrl', 'c')
    time.sleep(0.5)  # small wait to ensure clipboard updates

    Chat_History = pyperclip.paste()
    print(Chat_History)

    if is_last_sender(Chat_History):
        completion = client.chat.completions.create(
            model="gemini-2.5-flash",
            messages=[
                {"role": "system", "content": "You are a person named Kartikey who speaks hindi but its like hinglish as well as english. You are from India and you are a normal person. You analyze the chat history and respond like Kartikey. Output should be next chat response as Kartikey(text message only)"},
                {"role": "user", "content": Chat_History}
            ]
        )

        response = completion.choices[0].message.content
        pyperclip.copy(response)

        pyautogui.click(1428, 971)
        time.sleep(0.5)  # small wait before pasting

        pyautogui.hotkey('ctrl', 'v')
        time.sleep(0.5)  # small wait before pressing enter

        pyautogui.press('enter')


