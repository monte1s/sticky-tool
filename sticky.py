import pyautogui
import random
import time
from pynput import mouse
import threading
import os
import sys

stop_flag = False  # Global stop flag

# 📌 Stop script on mouse click
def on_click(x, y, button, pressed):
    if pressed:
        print("Mouse clicked — exiting.")
        os._exit(0)  # Force kill

listener = mouse.Listener(on_click=on_click)
listener.daemon = True
listener.start()

# ✅ Main logic
if __name__ == '__main__':
    try:
        run_minutes = float(input("..."))
    except ValueError:
        print("Invalid input. Please enter a number.")
        run_minutes = 40

    print("--->", run_minutes)

    start_time = time.time()
    end_time = start_time + (run_minutes * 60)

    while not stop_flag and time.time() < end_time:
        t1 = int((random.random() * 100) % 7)
        if t1 == 0:
            pyautogui.keyDown("ALT")
            for _ in range(1 + int(random.random() * 4)):
                pyautogui.hotkey("TAB")
                time.sleep(0.1)
            pyautogui.keyUp("ALT")
        elif t1 == 1:
            pyautogui.keyDown("CTRL")
            for _ in range(1 + int(random.random() * 4)):
                pyautogui.hotkey("TAB")
                time.sleep(0.1)
            pyautogui.keyUp("CTRL")
        elif t1 == 2:
            pyautogui.hotkey("PAGEUP")
        elif t1 == 3:
            pyautogui.hotkey("PAGEDOWN")
        elif t1 == 4:
            for _ in range(int(random.random() * 10)):
                pyautogui.hotkey("DOWN")
                time.sleep(0.1)
        elif t1 == 5:
            for _ in range(int(random.random() * 10)):
                pyautogui.hotkey("UP")
                time.sleep(0.1)
        else:
            if t1 % 2 == 0:
                pyautogui.moveTo(420, 130, 2, pyautogui.easeInQuad)
            else:
                pyautogui.moveTo(600, 300, 2, pyautogui.easeInQuad)

        time.sleep(10 + random.random() * 15)

    print("✅ Script finished.")
