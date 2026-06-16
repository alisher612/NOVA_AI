import psutil


def battery_status():

    battery = psutil.sensors_battery()

    if battery is None:
        return "Battery information is not available."

    percent = battery.percent
    plugged = battery.power_plugged

    if plugged:
        return f"The battery is {percent} percent and charging."
    else:
        return f"The battery is {percent} percent and not charging."


def storage_status():

    disk = psutil.disk_usage('/')

    total = round(disk.total / (1024**3), 2)
    used = round(disk.used / (1024**3), 2)
    free = round(disk.free / (1024**3), 2)

    return f"Total storage is {total} GB. Used {used} GB and free space is {free} GB."


def hardware_status():

    cpu = psutil.cpu_percent(interval=1)

    ram = psutil.virtual_memory()

    total_ram = round(ram.total / (1024**3), 2)
    used_ram = round(ram.used / (1024**3), 2)

    return f"CPU usage is {cpu} percent. RAM usage is {used_ram} GB out of {total_ram} GB."