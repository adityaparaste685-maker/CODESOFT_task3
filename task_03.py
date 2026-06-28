import tkinter as tk
from tkinter import messagebox
import random
import string

# Function to generate password
def generate_password():
    try:
        length = int(length_entry.get())

        if length < 4:
            messagebox.showwarning(
                "Warning",
                "Password length should be at least 4."
            )
            return

        characters = (
            string.ascii_letters +
            string.digits +
            string.punctuation
        )

        password = ''.join(
            random.choice(characters)
            for _ in range(length)
        )

        password_var.set(password)

    except ValueError:
        messagebox.showerror(
            "Error",
            "Please enter a valid number."
        )

# Function to copy password
def copy_password():
    password = password_var.get()

    if password:
        root.clipboard_clear()
        root.clipboard_append(password)
        messagebox.showinfo(
            "Copied",
            "Password copied to clipboard!"
        )

# Main Window
root = tk.Tk()
root.title("Password Generator")
root.geometry("500x350")
root.resizable(False, False)
root.configure(bg="#2C3E50")

# Heading
title = tk.Label(
    root,
    text="PASSWORD GENERATOR",
    font=("Arial", 20, "bold"),
    bg="#2C3E50",
    fg="white"
)
title.pack(pady=20)

# Length Input
length_label = tk.Label(
    root,
    text="Enter Password Length:",
    font=("Arial", 12),
    bg="#2C3E50",
    fg="white"
)
length_label.pack()

length_entry = tk.Entry(
    root,
    font=("Arial", 14),
    justify="center"
)
length_entry.pack(pady=10)

# Generate Button
generate_btn = tk.Button(
    root,
    text="Generate Password",
    font=("Arial", 12, "bold"),
    bg="#27AE60",
    fg="white",
    width=20,
    command=generate_password
)
generate_btn.pack(pady=10)

# Password Display
password_var = tk.StringVar()

password_entry = tk.Entry(
    root,
    textvariable=password_var,
    font=("Consolas", 14),
    width=30,
    justify="center",
    bd=3
)
password_entry.pack(pady=15)

# Copy Button
copy_btn = tk.Button(
    root,
    text="Copy Password",
    font=("Arial", 12, "bold"),
    bg="#3498DB",
    fg="white",
    width=20,
    command=copy_password
)
copy_btn.pack(pady=10)

# Footer
footer = tk.Label(
    root,
    text="Python GUI Project",
    font=("Arial", 10),
    bg="#2C3E50",
    fg="lightgray"
)
footer.pack(side="bottom", pady=10)

root.mainloop()