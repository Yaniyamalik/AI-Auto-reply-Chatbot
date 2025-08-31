import pyautogui
import time
import pyperclip
import google.generativeai as genai

API_KEY = ""
genai.configure(api_key=API_KEY)
model = genai.GenerativeModel("gemini-1.5-flash")

GEMINI_PERSONA = """
You are name, a software developer
Always reply in a mix of Hindi and English.
Keep replies short and casual, like real WhatsApp chat.
Only send text messages. Do not add dates or sender names.
"""

def ask_gemini(user_message):
    try:
        prompt = f"{GEMINI_PERSONA}\nMessage from : {user_message}\nYour reply:"
        response = model.generate_content(prompt)
        return response.text.strip()
    except Exception as e:
        return f"Error: {e}"

pyautogui.FAILSAFE = False
time.sleep(3)

drag_start_x, drag_start_y = 669, 228
drag_end_x, drag_end_y = 1887, 920
input_box_x, input_box_y = 863, 979

last_message = None  

while True:
    # Select messages
    pyautogui.moveTo(drag_start_x, drag_start_y, duration=0.2)
    pyautogui.mouseDown()
    pyautogui.moveTo(drag_end_x, drag_end_y, duration=1.0)
    pyautogui.mouseUp()

    time.sleep(0.3)
    pyautogui.hotkey('ctrl', 'c')
    time.sleep(0.2)

    text = pyperclip.paste().strip()
    print("Copied text:")
    print(text)

    lines = [line.strip() for line in text.split('\n') if line.strip()]

    if not lines:
        print("No messages copied, retrying...")
        time.sleep(5)
        continue

    # Filter out your own replies (lines ending with #YANIYA)
    messages = [line for line in lines if not line.endswith("#YANIYA")]

    if not messages:
        print("No  messages found, waiting...")
        time.sleep(5)
        continue

    current_message = messages[-1]

    if current_message == last_message:
        print("No new message from , waiting...")
        time.sleep(5)
        continue

    # New message detected, update and reply
    last_message = current_message

    reply = ask_gemini(current_message)
    print("Gemini's reply:")
    print(reply)

    reply_to_send = reply + " #YANIYA"

    pyautogui.click(input_box_x, input_box_y)
    time.sleep(0.2)
    pyperclip.copy(reply_to_send)
    pyautogui.hotkey('ctrl', 'v')
    time.sleep(0.2)
    pyautogui.press('enter')

    print("Reply sent. Waiting for new messages...")
    time.sleep(10)
