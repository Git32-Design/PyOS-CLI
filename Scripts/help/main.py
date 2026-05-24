from colorama import Fore, init
import os
from pathlib import Path
import sys

# 默认显示 scripts，也可通过 help scripts|workers 指定
condition = sys.argv[1] if len(sys.argv) > 1 else "scripts"

init()
def color(col, txt):
    col_dict = {
        "1": Fore.RED,
        "2": Fore.GREEN,
        "3": Fore.BLUE,
        "4": Fore.CYAN
    }
    return f"{col_dict.get(col, '')}{txt}{Fore.RESET}"

base_dir = Path(__file__).parent.parent.parent / condition.capitalize()
os.chdir(base_dir)

targets = os.listdir()

def get(name):
    info_path = base_dir / name / "info.txt"
    if not info_path.exists():
        return None
    with open(info_path, "r") as file:
        content = file.read()
        data = {}
        for line in content.strip().split("\n"):
            key, value = line.split(" ", 1)
            data[key] = value.strip().strip('"')
    return f"{name} | {data.get('Contributor', '')} | {data.get('Latest', '')} | {data.get('Description', '')} | {data.get('Usage', '')}"

print(color("2", f"{condition} | Contributor | Latest Version | Description | Usage"))
for script in targets:
    if os.path.isdir(script):
        result = get(script)
        if result:
            print(result)