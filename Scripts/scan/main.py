from colorama import Fore, init
import os
from pathlib import Path
import logrec, time
import sys

# args handle
scan_type = sys.argv[1] if len(sys.argv) > 1 else ""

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
    if scan_type == "scripts":
        target_dir = "./Scripts"
    elif scan_type == "workers":
        target_dir = "./Workers"
    else:
        print(color("1", f"错误: 未知类型 '{scan_type}'"))
        logger.err(f"Unknown type '{scan_type}' in scan function")
        
    items = os.listdir(target_dir)
    print(f"发现{len(items)}个{scan_type}:")
    for item in items:
        print(f" - {item}")
    logger.log(f"Scanned {scan_type} successfully")
except Exception as e:
    print(color("1", f"扫描{scan_type}时发生错误: {e}"))
    logger.err(f"Error scanning {scan_type}: {e}")