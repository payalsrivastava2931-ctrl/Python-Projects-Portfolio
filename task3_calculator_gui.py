import tkinter as tk
from tkinter import messagebox

def click(event):
    text = event.widget.cget("text")
    if text == "=":
        try:
            expression = screen.get()
            result = eval(expression)
            screen_var.set(result)
        except Exception:
            messagebox.showerror("Error", "Invalid Expression")
            screen_var.set("")
    elif text == "C":
        screen_var.set("")
    else:
        screen_var.set(screen_var.get() + text)

root = tk.Tk()
root.title("Calculator")
root.geometry("320x460")
root.configure(bg="#222222")

screen_var = tk.StringVar()
screen = tk.Entry(
    root,
    textvar=screen_var,
    font=("Arial", 24, "bold"),
    justify="right",
    bd=10,
    relief="flat",
    bg="#333333",
    fg="white"
)
screen.pack(fill="x", padx=12, pady=18, ipady=10)

buttons = [
    ["7", "8", "9", "/"],
    ["4", "5", "6", "*"],
    ["1", "2", "3", "-"],
    ["C", "0", ".", "+"],
    ["="]
]

for row in buttons:
    frame = tk.Frame(root, bg="#222222")
    frame.pack(expand=True, fill="both", padx=10, pady=3)
    for btn_text in row:
        color = "#ff9500" if btn_text in ["/", "*", "-", "+", "="] else "#444444"
        if btn_text == "C":
            color = "#d9534f"
        btn = tk.Button(
            frame,
            text=btn_text,
            font=("Arial", 18, "bold"),
            bg=color,
            fg="white",
            relief="flat",
            bd=0
        )
        btn.pack(side="left", expand=True, fill="both", padx=4, pady=4)
        btn.bind("<Button-1>", click)

root.mainloop()
