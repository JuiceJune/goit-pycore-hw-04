from pathlib import Path
import sys
from colorama import Fore, Style

def show_directory(path, space=0):
    for item in path.iterdir():
        if item.is_dir():
            print(Fore.BLUE + " " * space + item.name + "/" + Style.RESET_ALL)
            show_directory(item, space + 4)
        else:
            print(Fore.YELLOW + " " * space + item.name + Style.RESET_ALL)

try:
    path_param = sys.argv[1]
    folder_path = Path(path_param)

    if not folder_path.exists():
        print("Path does not exist")
        sys.exit(1)
    elif not folder_path.is_dir():
        print("It is not a folder")
        sys.exit(1)

    print(Fore.BLUE + folder_path.name + "/" + Style.RESET_ALL)
    show_directory(folder_path, space=4)
except IndexError:
    print("Use one parameter for path")