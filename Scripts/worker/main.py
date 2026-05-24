from colorama import Fore, init
import os
from pathlib import Path
import logrec, time
import sys
import subprocess

worker_name = sys.argv[1]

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

try:
    worker_path = f"./Workers/{worker_name}/main.py"
    if not os.path.exists(worker_path):
        print(color("1", f"Error: Worker '{worker_name}' not found"))
        logger.err(f"Worker '{worker_name}' not found")
        
    cmd = ['python', worker_path]
    result = subprocess.run(cmd)
    logger.log(f"Execute worker '{worker_name}' successfully")
except Exception as e:
    print(color("1", f"Error in worker runtime: {e}"))
    logger.err(f"Error executing worker '{worker_name}': {e}")