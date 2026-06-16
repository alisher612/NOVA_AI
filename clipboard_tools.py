import pyautogui
import time

# COPY function
def copy_text():
    time.sleep(0.3)
    pyautogui.hotkey("ctrl", "c")

# DROP function (formerly paste)
def drop_text():
    time.sleep(0.3)
    pyautogui.hotkey("ctrl", "v")

    