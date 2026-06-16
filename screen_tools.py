import pyautogui
import time
import os
from datetime import datetime


def capture_screenshot(speak):

    speak("Capturing screenshot")

    # small delay so the screen stabilizes
    time.sleep(1)

    # create screenshots folder
    folder = "screenshots"
    os.makedirs(folder, exist_ok=True)

    filename = f"screenshot_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"

    path = os.path.join(folder, filename)

    screenshot = pyautogui.screenshot()

    screenshot.save(path)

    speak("Screenshot saved successfully")