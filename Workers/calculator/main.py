"""
PyOS - Alpha 1.0.0|Python Operating System
License: MIT Git32-Design 2026
Description: PyOS is a Operating System CLI, like DOS(Disk Operating System), but it is a CLI(Command Line Interface), not a GUI(Graphical User Interface).If you want to contribute to this project, please visit the Github repository: https://github.com/Git32-Design/PyOS-CLI
"""

import os
import logrec  # 依然打日志
from colorama import Fore, init
import threading
import requests
import subprocess
import sys
import time
import math
import re
import random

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
    print(color("1", f"错误: Init time error | Exception {e}"))
    exit(1)

# ========Inside functions========

def MacroParser(filename):
    macro_dir = os.path.join(os.path.dirname(__file__), "macros")
    macro_path = os.path.join(macro_dir, filename)
    
    if not os.path.exists(macro_path):
        return {"error": f"Macro file '{filename}' not found"}
    
    results = {}
    with open(macro_path, "r", encoding="utf-8") as f:
        for i, line in enumerate(f, 1):
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            try:
                results[i] = safeEval(line)
            except Exception as e:
                results[i] = f"Error: {e}"
    return results


def safeEval(expr):
    allowed_funcs = {"sin", "cos", "tan", "log", "exp", "sqrt", "pow", "randint", "randfloat",
                     "turn", "binary", "octal", "hex"}
    allowed_chars = "0123456789+-*/().%^ _,."
    
    # 第一道锁: 只允许白名单字符
    for c in expr:
        if c not in allowed_chars and not c.isalpha():
            return f"SafeEval: forbidden character '{c}'"
    
    # 第二道锁: 提取所有标识符，只放行 allowed_funcs 白名单
    identifiers = re.findall(r'[a-zA-Z_]\w*', expr)
    for ident in identifiers:
        if ident not in allowed_funcs and ident not in {"pi", "e"}:
            return f"SafeEval: unknown identifier '{ident}'"
    
    # 第三道锁: 禁止危险关键字
    dangerous = ["__import__", "eval", "exec", "open", "os.", "sys.", "subprocess", "import"]
    expr_lower = expr.lower()
    for d in dangerous:
        if d in expr_lower:
            return f"SafeEval: dangerous keyword '{d}' blocked"
    
    # 第四道锁: eval 沙箱，空 builtins + 白名单函数
    safe_locals = {
        "sin": lambda x: math.sin(math.radians(x)),
        "cos": lambda x: math.cos(math.radians(x)),
        "tan": lambda x: math.tan(math.radians(x)),
        "log": math.log,
        "exp": math.exp,
        "sqrt": math.sqrt,
        "pow": math.pow,
        "randint": lambda x, y: random.randint(int(x), int(y)),
        "randfloat": lambda x, y: random.uniform(float(x), float(y)),
        "turn": lambda x, y: int(x, int(y)),
        "binary": lambda x: int(x, 2),
        "octal": lambda x: int(x, 8),
        "hex": lambda x: int(x, 16),
        "math": math,
        "pi": math.pi,
        "e": math.e,
    }
    
    return eval(expr, {"__builtins__": {}}, safe_locals)

# ========Scripts handle========
def basic():
    ops = {
        '+': lambda x, y: x + y,
        '-': lambda x, y: x - y,
        '*': lambda x, y: x * y,
        '/': lambda x, y: x / y if y != 0 else float('inf'),
        '%': lambda x, y: x % y if y != 0 else float('inf'),
        '^': lambda x, y: x ** y,
        '//': lambda x, y: x // y if y != 0 else float('inf')
    }
    
    def help():
        print(color("4", "Operators"))
        for op in ops.items():
            print(color("4", f"{op}"))
            
    ops.update({
        "help": help
    })
    
    while True:
        try:
            cmd_input = input(color("1", f"Basic[{Short_Timestamp}]> ")).strip()
            if not cmd_input:
                continue
            
            parts = cmd_input.split()
            cmd = parts[0]
            args = parts[1:]
            if cmd in ops:
                print(ops[cmd](*[float(x) for x in args]))
                logger.log(f"Calculated expression: {cmd_input}.")
            elif cmd == "exit":
                print(color("2", "Exit basic environment..."))
                logger.log("Exited basic environment.")
                break
            else:
                print(color("1", f"Error: Unknown command '{cmd}'"))
            
            logger.log(f"Executed command: {cmd_input}.")
        except Exception as e:
            print(color("1", f"Error: {e}"))
            logger.err(f"Error in basic mode runtime: {e}")
    pass
def science():
    ops = {
        'sin': lambda x: math.sin(math.radians(x)),
        'cos': lambda x: math.cos(math.radians(x)),
        'tan': lambda x: math.tan(math.radians(x)),
        'log': lambda x: math.log(x),
        'exp': lambda x: math.exp(x),
        'sqrt': lambda x: math.sqrt(x),
        'pow': lambda x, y: math.pow(x, y),
        'randint': lambda x, y: random.randint(int(x), int(y)),
        'randfloat': lambda x, y: random.uniform(float(x), float(y))
    }
    
    def help():
        print(color("4", "Operators"))
        for op in ops.items():
            print(color("4", f"{op}"))
            
    ops.update({
        "help": help
    })
    
    while True:
        try:
            cmd_input = input(color("2", f"Science[{Short_Timestamp}]> ")).strip()
            if not cmd_input:
                continue
            
            parts = cmd_input.split()
            cmd = parts[0]
            args = parts[1:]
            if cmd in ops:
                print(ops[cmd](*[float(x) for x in args]))
                logger.log(f"Calculated expression: {cmd_input}.")
            elif cmd == "exit":
                print(color("2", "Exit science environment..."))
                logger.log("Exited science environment.")
                break
            else:
                print(color("1", f"Error: Unknown operator '{cmd}'"))
            
            logger.log(f"Executed command: {cmd_input}.")
        except Exception as e:
            print(color("1", f"Error: {e}"))
            logger.err(f"Error in science mode runtime: {e}")
    pass
def radix():
    ops = {
        'turn': lambda x, y: int(x, int(y)),
        'binary': lambda x: int(x, 2),
        'octal': lambda x: int(x, 8),
        'hex': lambda x: int(x, 16)
    }
    
    def help():
        print(color("4", "Operators"))
        for op in ops.items():
            print(color("4", f"{op}"))
            
    ops.update({
        "help": help
    })
    
    while True:
        try:
            cmd_input = input(color("3", f"Radix[{Short_Timestamp}]> ")).strip()
            if not cmd_input:
                continue
            
            parts = cmd_input.split()
            cmd = parts[0]
            args = parts[1:]
            if cmd in ops:
                print(ops[cmd](*[float(x) for x in args]))
                logger.log(f"Calculated expression: {cmd_input}.")
            elif cmd == "exit":
                print(color("2", "Exit radix environment..."))
                logger.log("Exited radix environment.")
                break
            else:
                print(color("1", f"Error: Unknown operator '{cmd}'"))
            
            logger.log(f"Executed command: {cmd_input}.")
        except Exception as e:
            print(color("1", f"Error: {e}"))
            logger.err(f"Error in science mode runtime: {e}")
    pass

def custom():
    def createMacro(filename):
        """逐行编辑创建宏文件，输入 :done 保存退出，:cancel 放弃"""
        macro_dir = os.path.join(os.path.dirname(__file__), "macros")
        os.makedirs(macro_dir, exist_ok=True)
        macro_path = os.path.join(macro_dir, filename)
        
        if os.path.exists(macro_path):
            overwrite = input(color("6", f"File '{filename}' already exists. Overwrite? (y/n): ")).strip().lower()
            if overwrite != "y":
                return color("6", "Cancelled.")
        
        print(color("4", f"Creating macro '{filename}' — type one expression per line."))
        print(color("4", "  # comment lines are ignored"))
        print(color("4", "  Type :done to save, :cancel to discard"))
        
        lines = []
        while True:
            try:
                line = input(color("6", f"  [{len(lines)+1}] ")).strip()
            except (EOFError, KeyboardInterrupt):
                print()
                break
            
            if line == ":done":
                if not lines:
                    print(color("1", "No content to save."))
                    return None
                break
            elif line == ":cancel":
                print(color("6", "Macro creation cancelled."))
                return None
            elif line:
                lines.append(line)
        
        with open(macro_path, "w", encoding="utf-8") as f:
            f.write("\n".join(lines) + "\n")
        
        print(color("2", f"Macro '{filename}' saved with {len(lines)} expression(s)."))
        logger.log(f"Created macro file: {filename} ({len(lines)} lines)")
        return None

    ops = {
        'sin': lambda x: safeEval(f"sin({x})"),
        'cos': lambda x: safeEval(f"cos({x})"),
        'tan': lambda x: safeEval(f"tan({x})"),
        'log': lambda x: safeEval(f"log({x})"),
        'exp': lambda x: safeEval(f"exp({x})"),
        'sqrt': lambda x: safeEval(f"sqrt({x})"),
        'pow': lambda x, y: safeEval(f"pow({x},{y})"),
        'randint': lambda x, y: safeEval(f"randint({x},{y})"),
        'randfloat': lambda x, y: safeEval(f"randfloat({x},{y})"),
        'eval': lambda *args: safeEval(" ".join(args)),
        'macro': lambda f: MacroParser(f),
        'create': lambda f: createMacro(f),
    }
    
    def help():
        print(color("4", "Commands: sin cos tan log exp sqrt pow randint randfloat"))
        print(color("4", "  eval <expr>   - Calculate expression, e.g., eval 2 + 3 * 4"))
        print(color("4", "  macro <file>  - Run macro file under macros/"))
        print(color("4", "  create <file> - Create a new macro file interactively"))
        print(color("4", "  exit          - Exit this mode"))
            
    ops.update({"help": help})
    
    while True:
        try:
            cmd_input = input(color("4", f"Custom[{Short_Timestamp}]> ")).strip()
            if not cmd_input:
                continue
            
            parts = cmd_input.split()
            cmd = parts[0]
            args = parts[1:]
            if cmd in ops:
                result = ops[cmd](*args)
                if isinstance(result, dict):
                    for line_no, val in result.items():
                        print(color("2", f"  [{line_no}] {val}"))
                else:
                    print(result)
                logger.log(f"Calculated expression: {cmd_input}.")
            elif cmd == "exit":
                print(color("2", "Exit custom environment..."))
                logger.log("Exited custom environment.")
                break
            else:
                print(color("1", f"Error: Unknown operator '{cmd}'"))
            
            logger.log(f"Executed command: {cmd_input}.")
        except Exception as e:
            print(color("1", f"Error: {e}"))
            logger.err(f"Error in custom mode runtime: {e}")

scripts = {
    "basic": basic,
    "science": science,
    "radix": radix,
    "custom": custom
}

scripts_info = {
    "basic": {
        "Contributor": "Git32-Design",
        "Date": "2026-5-24",
        "Description": "Basic calculate environment, support + - * / ( ) and other basic calculate symbols."
    },
    "science": {
        "Contributor": "Git32-Design",
        "Date": "2026-5-24",
        "Description": "Scientific calculate environment, support advanced math functions.(e.g. sin cos tan log exp)"
    },
    "radix": {
        "Contributor": "Git32-Design",
        "Date": "2026-5-24",
        "Description": "Radix calculate environment, support different number bases calculations."
    },
    "custom": {
        "Contributor": "Git32-Design",
        "Date": "2026-5-24",
        "Description": "Custom calculate environment, support free-form expressions and macro files."
    }
}

def help():
    print(color("4", "Modes | Contributor | Date | Description"))
    for mode, info in scripts_info.items():
        print(color("4", f"{mode} | {info['Contributor']} | {info['Date']} | {info['Description']}"))

scripts.update({
    "help": help
})

# ========Main========
def main():
    while True:
        try:
            cmd_input = input(color("3", f"Calculator[{Short_Timestamp}]> ")).strip()
            if not cmd_input:
                continue
            
            parts = cmd_input.split()
            cmd = parts[0]
            args = parts[1:]
            if cmd in scripts:
                scripts[cmd](*args)
            elif cmd == "exit":
                print(color("2", "Exit worker process and back to PyOS environment..."))
                logger.log("Worker process exited by user command.")
                break
            else:
                print(color("1", f"Error: Unknown command '{cmd}'"))
            
            logger.log(f"Executed command: {cmd_input}.")
        except Exception as e:
            print(color("1", f"Error: {e}"))
            logger.err(f"Error in main loop: {e}")

main()