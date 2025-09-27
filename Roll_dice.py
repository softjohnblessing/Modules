import tkinter as tk
import random

# Dice colors
colors = ["red", "green", "blue", "purple", "orange", "brown", "teal"]

def roll_dice():
    # Generate random number between 1 and 6
    number = random.randint(1, 6)
    color = random.choice(colors)
    result_label.config(text=str(number), fg=color)

# Create main window
root = tk.Tk()
root.title("Roll Dice Game")
root.geometry("300x250")

# Instruction label
instruction = tk.Label(root, text="Click the button to roll the dice!", font=("Arial", 12))
instruction.pack(pady=10)

# Result label
result_label = tk.Label(root, text="", font=("Arial", 40, "bold"))
result_label.pack(pady=20)

# Roll button
roll_button = tk.Button(root, text="Roll Dice", font=("Arial", 14), command=roll_dice)
roll_button.pack(pady=10)

# Run the app
root.mainloop()
