import tkinter as tk
import random

# List of colours for random greetings
colors = ["red", "green", "blue", "purple", "orange", "teal"]

def greet():
    name = entry.get().strip()
    if name:
        color = random.choice(colors)
        greeting_label.config(text=f"Hello, {name}!", fg=color)
    else:
        greeting_label.config(text="Please enter your name.", fg="black")

def reset():
    entry.delete(0, tk.END)
    greeting_label.config(text="", fg="black")

# Create main window
root = tk.Tk()
root.title("Greeting App")
root.geometry("300x200")

# Widgets
label = tk.Label(root, text="Enter your name:")
label.pack(pady=5)

entry = tk.Entry(root, width=30)
entry.pack(pady=5)

greet_button = tk.Button(root, text="Greet", command=greet)
greet_button.pack(pady=5)

reset_button = tk.Button(root, text="Reset", command=reset)
reset_button.pack(pady=5)

greeting_label = tk.Label(root, text="", font=("Arial", 14))
greeting_label.pack(pady=20)

# 🚀 Keep window open
root.mainloop()
