from colorama import Fore, init
import os
from pathlib import Path
import logrec, time
import sys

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
    "date": Short_Timestamp,
    "time": time.strftime("%H:%M:%S"),
    "other": time.strftime("%A, %B %d, %Y")
}

for k, v in info.items():
    print(color("2", f"{k}: {v}"))