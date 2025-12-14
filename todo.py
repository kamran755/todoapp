import tkinter as tk
from tkinter import messagebox

FILENAME = "tasks.txt"

def load_tasks():
    try:
        with open(FILENAME, "r", encoding="utf-8") as f:
            for line in f:
                task = line.strip()
                if task:
                    listbox.insert(tk.END, task)
    except FileNotFoundError:
        pass

def add_task():
    task = entry.get().strip()
    if task == "":
        messagebox.showwarning("Warning", "Task khali nahi ho sakta.")
        return
    listbox.insert(tk.END, task)
    entry.delete(0, tk.END)

def delete_task():
    try:
        index = listbox.curselection()[0]
        listbox.delete(index)
    except IndexError:
        messagebox.showwarning("Warning", "Pehle koi task select karo.")

def save_and_exit():
    with open(FILENAME, "w", encoding="utf-8") as f:
        tasks = listbox.get(0, tk.END)
        for t in tasks:
            f.write(t + "\n")
    root.destroy()

root = tk.Tk()
root.title("Kamran's To-Do List")
root.geometry("400x500")
root.resizable(False, False)

title_label = tk.Label(root, text="To-Do List", font=("Arial", 20, "bold"))
title_label.pack(pady=10)

entry = tk.Entry(root, font=("Arial", 12))
entry.pack(fill="x", padx=20, pady=5)

add_btn = tk.Button(root, text="Add Task", bg="green", fg="white",
                    font=("Arial", 11, "bold"), command=add_task)
add_btn.pack(pady=5)

frame = tk.Frame(root)
frame.pack(fill="both", expand=True, padx=20, pady=10)

scrollbar = tk.Scrollbar(frame)
scrollbar.pack(side="right", fill="y")

listbox = tk.Listbox(frame, font=("Arial", 12),
                     yscrollcommand=scrollbar.set)
listbox.pack(side="left", fill="both", expand=True)
scrollbar.config(command=listbox.yview)

delete_btn = tk.Button(root, text="Delete Task", bg="red", fg="white",
                       font=("Arial", 11, "bold"), command=delete_task)
delete_btn.pack(pady=5)

save_btn = tk.Button(root, text="Save & Exit", bg="cyan", fg="black",
                     font=("Arial", 11, "bold"), command=save_and_exit)
save_btn.pack(pady=5)

load_tasks()
root.mainloop()
