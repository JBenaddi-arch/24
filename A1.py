import tkinter as tk
from tkinter import messagebox

WORKSHOP_DATE = "December 15, 2026"


def check_in():
    participant_name = name_entry.get().strip()

    if not participant_name:
        messagebox.showwarning("Missing Name", "Please enter your name before checking in.")
        return

    welcome_message = (
        f"Welcome, {participant_name}!\n"
        f"You are checked in for the Python & Tkinter Workshop.\n"
        f"Workshop Date: {WORKSHOP_DATE}\n"
        f"We are excited to have you join us."
    )

    greeting_text.config(state=tk.NORMAL)
    greeting_text.delete("1.0", tk.END)
    greeting_text.insert(tk.END, welcome_message)
    greeting_text.config(state=tk.DISABLED)


root = tk.Tk()
root.title("Workshop Participant Greeting")
root.geometry("460x360")
root.resizable(False, False)
root.configure(padx=16, pady=16)

title_label = tk.Label(
    root,
    text="Workshop Participant Check-In",
    font=("Arial", 14, "bold")
)
title_label.pack(pady=(0, 6))

instruction_label = tk.Label(
    root,
    text="Enter your full name below and click Check In to view your welcome details.",
    font=("Arial", 10),
    wraplength=420,
    justify="center"
)
instruction_label.pack(pady=(0, 12))

input_frame = tk.Frame(root)
input_frame.pack(pady=(0, 12))

name_label = tk.Label(input_frame, text="Participant Name:", font=("Arial", 10, "bold"))
name_label.pack(side=tk.LEFT, padx=(0, 8))

name_entry = tk.Entry(input_frame, width=28, font=("Arial", 10))
name_entry.pack(side=tk.LEFT)
name_entry.focus()

check_in_button = tk.Button(
    root,
    text="Check In",
    font=("Arial", 10, "bold"),
    width=14,
    command=check_in
)
check_in_button.pack(pady=(0, 14))

greeting_text = tk.Text(
    root,
    width=52,
    height=7,
    font=("Arial", 10),
    wrap=tk.WORD,
    state=tk.DISABLED
)
greeting_text.pack()

root.mainloop()