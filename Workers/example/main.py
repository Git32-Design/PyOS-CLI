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
    if os.path.exists("./") == False:
        os.mkdir("./WorkerHistory")
    logger = logrec.LogRecorder(f"./WorkerHistory/{Short_Timestamp}.log")
except Exception as e :
    print(color("1", f"Error: Init time error | Exception {e}"))
    exit(1)

# ========Scripts handle========
def builtin_script(a=None, b=None, **kwargs):
    print(f"This is a built-in script, parameter a: {a}, parameter b: {b}")

scripts = {
    "example": builtin_script
}
    
# ========Main========
def main():
    while True:
        try:
            cmd_input = input(color("3", f"TestWorker[{Short_Timestamp}]> ")).strip()
            if not cmd_input:
                continue
            
            parts = cmd_input.split()
            cmd = parts[0]
            args = parts[1:]
            if cmd in scripts:
                scripts[cmd](*args)
            elif cmd == "exit":
                print(color("2", "Exit  and back to PyOS..."))
                logger.log("Worker process exited by user command.")
                break
            else:
                print(color("1", f"错误: 未知命令 '{cmd}'"))
            
            logger.log(f"Executed command: {cmd_input}.")
        except Exception as e:
            print(color("1", f"错误: {e}"))
            logger.err(f"Error in main loop: {e}")

main()