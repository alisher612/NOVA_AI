import os
import shutil
from pathlib import Path

# Current working directory for Nova
current_directory = Path.home()


def go_to_directory(directory_name):
    """
    Change current working directory to a directory containing directory_name.
    """
    global current_directory

    for root, dirs, files in os.walk(Path.home()):
        if directory_name.lower() in os.path.basename(root).lower():
            current_directory = Path(root)
            return f"Moved to: {current_directory.resolve()}"

    return "Directory not found"


def create_folder(folder_name):
    """
    Create a folder in the current directory and return the full path.
    """
    try:
        path = current_directory / folder_name
        path.mkdir(parents=True, exist_ok=True)
        return f"Folder '{folder_name}' created at: {path.resolve()}"
    except Exception as e:
        return str(e)


def create_file(file_name):
    """
    Create a file in the current directory and return the full path.
    """
    try:
        path = current_directory / file_name
        path.touch(exist_ok=True)
        return f"File '{file_name}' created at: {path.resolve()}"
    except Exception as e:
        return str(e)


def delete_folder(folder_name):
    """
    Delete a folder in the current directory and return the full path.
    """
    try:
        path = current_directory / folder_name
        if path.exists() and path.is_dir():
            shutil.rmtree(path)
            return f"Folder '{folder_name}' deleted from: {path.resolve()}"
        else:
            return f"Folder '{folder_name}' does not exist at: {path.resolve()}"
    except Exception as e:
        return str(e)


def delete_file(file_name):
    """
    Delete a file in the current directory and return the full path.
    """
    try:
        path = current_directory / file_name
        if path.exists() and path.is_file():
            path.unlink()
            return f"File '{file_name}' deleted from: {path.resolve()}"
        else:
            return f"File '{file_name}' does not exist at: {path.resolve()}"
    except Exception as e:
        return str(e)


def search_item(name):
    """
    Search for a file or folder starting from the user's home directory.
    Returns up to 5 matches with full paths.
    """
    results = []

    for root, dirs, files in os.walk(Path.home()):
        for d in dirs:
            if name.lower() in d.lower():
                results.append(os.path.join(root, d))

        for f in files:
            if name.lower() in f.lower():
                results.append(os.path.join(root, f))

    if results:
        return "Found: " + ", ".join(results[:5])
    else:
        return "No file or folder found"