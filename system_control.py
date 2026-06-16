import re
import screen_brightness_control as sbc
from ctypes import cast, POINTER
from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume


# ----------- VOLUME HELPERS -----------

def get_volume_interface():
    device = AudioUtilities.GetSpeakers()
    interface = device.EndpointVolume
    return cast(interface, POINTER(IAudioEndpointVolume))


def get_current_volume():
    volume = get_volume_interface()
    return int(volume.GetMasterVolumeLevelScalar() * 100)


def set_volume(percent):
    volume = get_volume_interface()
    percent = max(0, min(100, percent))
    volume.SetMasterVolumeLevelScalar(percent / 100, None)


# ----------- SYSTEM COMMAND PROCESSOR -----------

def system_control(command, speak):

    command = command.lower()

    percent_match = re.search(r'(\d+)', command)

    if not percent_match:
        return False

    percent = int(percent_match.group(1))

    # ---------- BRIGHTNESS ----------
    if "brightness" in command:

        current = sbc.get_brightness()[0]

        if "increase" in command:

            new = min(100, current + percent)
            sbc.set_brightness(new)

            speak(f"Increasing brightness by {percent} percent")
            return True


        if "decrease" in command:

            new = max(0, current - percent)
            sbc.set_brightness(new)

            speak(f"Decreasing brightness by {percent} percent")
            return True


        if "set" in command:

            sbc.set_brightness(percent)

            speak(f"Setting brightness to {percent} percent")
            return True


    # ---------- VOLUME ----------
    if "volume" in command:

        current = get_current_volume()

        if "increase" in command:

            new = min(100, current + percent)
            set_volume(new)

            speak(f"Increasing volume by {percent} percent")
            return True


        if "decrease" in command:

            new = max(0, current - percent)
            set_volume(new)

            speak(f"Decreasing volume by {percent} percent")
            return True


        if "set" in command:

            set_volume(percent)

            speak(f"Setting volume to {percent} percent")
            return True
        
    return False



