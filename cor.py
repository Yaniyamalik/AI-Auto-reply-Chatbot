import pyautogui
import time

print("Move the mouse to your start point, you have 5 seconds...")
time.sleep(5)
start_pos = pyautogui.position()
print(f"Start position: {start_pos}")

print("Now move the mouse to your end point, you have 5 seconds...")
time.sleep(5)
end_pos = pyautogui.position()
print(f"End position: {end_pos}")
