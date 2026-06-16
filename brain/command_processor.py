import os
import urllib.parse
import subprocess

from system_control import system_control
from system_info import battery_status, storage_status, hardware_status
from screen_tools import capture_screenshot
from clipboard_tools import copy_text, drop_text

from file_manager.file_operations import (
    go_to_directory,
    create_folder,
    create_file,
    delete_folder,
    delete_file,
    search_item
)

from features.weather import get_weather
from features.news import get_news

# -------- Conversation State --------
waiting_for_weather_city = False

# ----------------- Predefined websites -----------------
sites = {
    "youtube": "https://youtube.com",
    "google": "https://google.com",
    "chatgpt": "https://chat.openai.com",
    "gemini": "https://gemini.google.com",
    "deepseek": "https://chat.deepseek.com",
    "facebook": "https://facebook.com",
    "instagram": "https://instagram.com",
    "tiktok": "https://tiktok.com",
    "linkedin": "https://linkedin.com"
}

aliases = {
    "youtube": ["youtube", "you tube"],
    "google": ["google"],
    "chatgpt": ["chatgpt", "chat g pt"],
    "gemini": ["gemini"],
    "deepseek": ["deepseek", "deep seek"],
    "facebook": ["facebook"],
    "instagram": ["instagram", "insta"],
    "tiktok": ["tiktok", "tik tok"],
    "linkedin": ["linkedin", "linked in"]
}

opened_videos = {}

firefox_path = r"C:\Program Files\Mozilla Firefox\firefox.exe"


def open_in_firefox(url):
    try:
        subprocess.Popen([firefox_path, url])
    except FileNotFoundError:
        print("Firefox not found. Check the path.")


def process_command(command, speak):
    global waiting_for_weather_city
    
    command = command.lower().strip()

   # remove wake word if present
    if command.startswith("nova"):
     command = command.replace("nova", "", 1).strip()
    words = command.split()

    # ================= WEATHER FOLLOW-UP =================
    if waiting_for_weather_city:
        city = command
        speak(get_weather(city))
        waiting_for_weather_city = False
        return

    # ================= FILE & FOLDER CONTROL =================
    if "create folder" in command:
        name = command.replace("create folder", "").strip()
        if name:
            speak(create_folder(name))
        return

    if "create file" in command:
        name = command.replace("create file", "").strip()
        if name:
            speak(create_file(name))
        return

    if "delete folder" in command:
        name = command.replace("delete folder", "").strip()
        if name:
            speak(delete_folder(name))
        return

    if "delete file" in command:
        name = command.replace("delete file", "").strip()
        if name:
            speak(delete_file(name))
        return

    if "go to" in command:
        name = command.replace("go to", "").replace("directory", "").strip()
        if name:
            speak(go_to_directory(name))
        return

    if "search for" in command:
        name = command.replace("search for", "").replace("file", "").replace("folder", "").strip()
        if name:
            speak(search_item(name))
        return

    # ================= SYSTEM INFORMATION =================
    if "battery" in words:
        speak(battery_status())
        return

    if "storage" in words or "disk" in words:
        speak(storage_status())
        return

    if "hardware" in words or "cpu" in words or "ram" in words:
        speak(hardware_status())
        return

    # ================= SCREENSHOT =================
    if "screenshot" in words:
        capture_screenshot(speak)
        return

    # ================= CLIPBOARD =================
    if command.startswith("copy"):
        speak("Copying")
        copy_text()
        return

    if command.startswith("drop"):
        speak("Dropping")
        drop_text()
        return

    # ================= SYSTEM CONTROLS =================
    if system_control(command, speak):
        return

    # ================= OPEN WEBSITES =================
    if command.startswith("open"):
        for site, names in aliases.items():
            for alias in names:
                if alias in command:
                    speak(f"Opening {site}")
                    open_in_firefox(sites[site])
                    return

    # ================= PLAY YOUTUBE VIDEO =================
    if command.startswith("play"):
        video_name = command.replace("play", "").strip()
        if video_name:
            speak(f"Playing {video_name}")
            query = urllib.parse.quote(video_name)
            url = f"https://www.youtube.com/results?search_query={query}"
            open_in_firefox(url)
            opened_videos[video_name] = "youtube"
        return

    # ================= CLOSE WEBSITE / VIDEO =================
    if command.startswith("close"):
        for video_name in list(opened_videos.keys()):
            if video_name in command:
                speak(f"Closing {video_name}")
                os.system("taskkill /f /im firefox.exe")
                del opened_videos[video_name]
                return

        for site, names in aliases.items():
            for name in names:
                if name in command:
                    speak(f"Closing {site}")
                    os.system("taskkill /f /im firefox.exe")
                    return

    # ================= WEATHER =================
    if "weather" in words:
        speak(get_weather("Islamabad"))
        return

    # ================= NEWS =================
    if "news" in words or "headlines" in words:
        speak(get_news())
        return

    # ================= SHUTDOWN =================
    if "shutdown computer" in command:
        speak("Shutting down the computer")
        os.system("shutdown /s /t 1")
        return

    # ================= UNKNOWN COMMAND =================
    speak("I did not understand the command")
