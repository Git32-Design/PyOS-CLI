"""
PyOS - Alpha 1.0.0|Python Operating System
License: MIT Git32-Design 2026
Description: PyOS is a Operating System CLI, like DOS(Disk Operating System), but it is a CLI(Command Line Interface), not a GUI(Graphical User Interface).If you want to contribute to this project, please visit the Github repository: https://github.com/Git32-Design/PyOS-CLI
"""

import os
import logrec
from colorama import Fore, init
import threading
import requests
import subprocess
import sys
import time

# Colorama initilization
init()

Short_Timestamp = time.strftime("%Y-%m-%d")

# Color out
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

# ========Initilization========
try :
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    if os.path.exists("./OShistory") == False:
        os.mkdir("./OPhistory")
    logger = logrec.LogRecorder(f"./OShistory/{Short_Timestamp}.log")
except Exception as e :
    print(color("1", f"Error: Init time error | Exception {e}"))
    exit(1)
    
logger.log("PyOS-CLI System initialized successfully")

# ========Scripts handle========

def execute(script, *args):
    try:
        script_path = f"./Scripts/{script}/main.py"
        if not os.path.exists(script_path):
            print(color("1", f"Error: Script '{script}' isn't exists"))
            logger.err(f"Script '{script}' not found")
            return
        
        cmd = ['python', script_path] + list(args)
        # Worker 需要交互，不捕获输出，直接接管终端
        if script == "worker":
            result = subprocess.run(cmd)
        else:
            result = subprocess.run(cmd, capture_output=True, text=True)
            print(result.stdout)
            if result.stderr:
                print(color("1", f"错误: {result.stderr}"))
                logger.err(f"{result.stderr} in '{script}' execute time")
        if script != "rstlogs":     # 'rstlogs' 脚本是清理日志指令，所以不可自行记录日志
            logger.log(f"Execute script '{script}' successfully")
    except Exception as e:
        print(color("1", f"Error in script runtime: {e}"))
        logger.err(f"Error executing script '{script}': {e}")

        
# ========Main========

while True :
    cmd = input(color(6, f"|-[PyOS-CLI {Short_Timestamp}]>"))

    # Command parsing
    if cmd.strip() == "exit":
        print(color("2", "Exiting PyOS-CLI System..."))
        logger.log("Exiting PyOS-CLI System")
        break
    elif cmd.strip():
        parts = cmd.split()
        script_name = parts[0]
        args = parts[1:] if len(parts) > 1 else []
        execute(script_name, *args)
    else:
        print(color("1", f"Error: Unknown command '{cmd}'"))
        logger.err(f"Unknown command '{cmd}'")