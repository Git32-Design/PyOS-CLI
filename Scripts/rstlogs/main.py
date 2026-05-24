from colorama import Fore, init
import os
import shutil
from pathlib import Path
import logrec, time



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
    
os.chdir(os.path.dirname(Path(__file__).parent.parent))  # Change the current working directory to the script's directory
if os.path.exists("./OShistory"):
    if os.path.isdir("./OShistory"):
        shutil.rmtree("./OShistory")
    else:
        os.remove("./OShistory")
os.mkdir("./OShistory")
