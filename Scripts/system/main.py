from colorama import Fore, init
import os
from pathlib import Path
import logrec, time
import sys
import platform
import psutil

Short_Timestamp = time.strftime("%Y-%m-%d")
init()
def color(col, txt):
    col_dict = {
        "1": Fore.RED,
        "2": Fore.GREEN,
        "3": Fore.BLUE,
        "4": Fore.CYAN,
        "5": Fore.BLACK,
        "6": Fore.YELLOW,
        "7": Fore.WHITE
    }
    return f"{col_dict.get(str(col), '')}{txt}{Fore.RESET}"

os.chdir(os.path.dirname(Path(__file__).parent))
logger = logrec.LogRecorder(f"./OShistory/{Short_Timestamp}.log")

os.chdir(os.path.dirname(Path(__file__).parent.parent))

info = {
    "OS": platform.system(),
    "OS Version": platform.version(),
    "Architecture": platform.machine(),
    "CPU Cores": psutil.cpu_count(logical=False),
    "CPU Threads": psutil.cpu_count(logical=True),
    "Total RAM (GB)": round(psutil.virtual_memory().total / (1024 ** 3), 2),
    "Disk Space (GB)": round(psutil.disk_usage('/').total / (1024 ** 3), 2),
    "Python Version": platform.python_version(),
    "PyOS Version": "Alpha 1.0.0"
}

for k, v in info.items():
    print(color("2", f"{k}: {v}"))