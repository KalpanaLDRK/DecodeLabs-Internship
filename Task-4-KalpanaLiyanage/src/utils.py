import os
from pathlib import Path

from colorama import Fore, Style


def create_output_folder(output_folder):
    Path(output_folder).mkdir(exist_ok=True)


def create_scan_folder(output_folder):
    output_path = Path(output_folder)
    output_path.mkdir(exist_ok=True)

    scan_number = 1
    while True:
        scan_folder = output_path / f"scan_{scan_number:03d}"
        if not scan_folder.exists():
            scan_folder.mkdir()
            return scan_folder
        scan_number += 1


def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")


def print_heading(title):
    print("=" * 60)
    print(title.center(60))
    print("=" * 60)


def print_success(message):
    print(Fore.GREEN + f"[OK] {message}" + Style.RESET_ALL)


def print_error(message):
    print(Fore.RED + f"[ERROR] {message}" + Style.RESET_ALL)


def print_info(message):
    print(Fore.CYAN + message + Style.RESET_ALL)


def pause():
    input(Fore.YELLOW + "\nPress Enter to continue..." + Style.RESET_ALL)
