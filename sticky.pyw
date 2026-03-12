import pyautogui
import random
import time
from pynput import mouse
import threading
import os
import sys

# Windows: poll mouse button state (works without global hook)
if sys.platform == "win32":
    import ctypes
    _user32 = ctypes.windll.user32
    VK_LBUTTON = 0x01
    VK_RBUTTON = 0x02

    def is_mouse_pressed():
        return (_user32.GetAsyncKeyState(VK_LBUTTON) & 0x8000) != 0 or (
            _user32.GetAsyncKeyState(VK_RBUTTON) & 0x8000
        ) != 0
else:
    def is_mouse_pressed():
        return False

stop_flag = False  # Global stop flag

def stop_script():
    global stop_flag
    stop_flag = True
    os._exit(0)

# 📌 Stop #1: pynput listener (global hook)
def on_click(x, y, button, pressed):
    if pressed:
        stop_script()

listener = mouse.Listener(on_click=on_click)
listener.daemon = True
listener.start()

# ✅ Main logic
if __name__ == '__main__':
    start_time = time.time()
    end_time = start_time + (60 * 60)

    while not stop_flag and time.time() < end_time:
        # 📌 Stop #2: poll mouse (backup when pynput hook doesn't work)
        if sys.platform == "win32" and is_mouse_pressed():
            stop_script()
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

        # Sleep in small chunks so we can stop on mouse click quickly
        sleep_total = 10 + random.random() * 15
        slept = 0.0
        while slept < sleep_total and not stop_flag:
            time.sleep(0.3)
            slept += 0.3
            if sys.platform == "win32" and is_mouse_pressed():
                stop_script()

    print("✅ Script finished.")
