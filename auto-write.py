import pyautogui
import time

pyautogui.FAILSAFE = True

text = input("Enter the text you want to type: ")
input("\n\n|------Press Enter to confirm.-----|\n\n")
print("Starting in 10 seconds... Switch to the target window.")

time.sleep(10)

for char in text:
    if char == '\n':
        pyautogui.press('enter')
    elif char == '\t':
        pyautogui.press('tab')
    else:
        pyautogui.press(char)
    time.sleep(0.02)