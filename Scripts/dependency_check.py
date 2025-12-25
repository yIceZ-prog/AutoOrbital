import importlib
import sys
import tkinter as tk
from tkinter import messagebox


REQUIRED_LIBRARIES = {
    "selenium": "selenium",
    "pyautogui": "pyautogui"
}


def check_dependencies():
    missing = []

    for lib_name, import_name in REQUIRED_LIBRARIES.items():
        try:
            importlib.import_module(import_name)
        except ImportError:
            missing.append(lib_name)

    if missing:
        root = tk.Tk()
        root.withdraw()

        messagebox.showerror(
            "Dependências ausentes",
            "As seguintes bibliotecas não estão instaladas:\n\n"
            + "\n".join(f"- {lib}" for lib in missing)
            + "\n\nInstale usando:\n\npip install -r requirements.txt"
        )

        root.destroy()
        sys.exit(1)