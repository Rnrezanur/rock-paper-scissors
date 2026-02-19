import tkinter as tk
import random

# Create main window
root = tk.Tk()
root.title("Rock Paper Scissors Game")
root.geometry("500x500")
root.config(bg="#f0f0f0")

choices = ["Rock", "Paper", "Scissors"]

user_score = 0
computer_score = 0

# Function to play game
def play(user_choice):
    global user_score, computer_score

    computer_choice = random.choice(choices)

    result_label.config(text=f"Computer chose: {computer_choice}")

    if user_choice == computer_choice:
        final_result.config(text="It's a Tie!", fg="orange")

    elif (user_choice == "Rock" and computer_choice == "Scissors") or \
         (user_choice == "Paper" and computer_choice == "Rock") or \
         (user_choice == "Scissors" and computer_choice == "Paper"):

        user_score += 1
        final_result.config(text="You Win! 🎉", fg="green")

    else:
        computer_score += 1
        final_result.config(text="You Lose! 😢", fg="red")

    score_label.config(text=f"Your Score: {user_score}   Computer Score: {computer_score}")

# Title Label
title = tk.Label(root, text="Rock Paper Scissors", font=("Arial", 22, "bold"), bg="#f0f0f0")
title.pack(pady=20)

# Result Label
result_label = tk.Label(root, text="", font=("Arial", 14), bg="#f0f0f0")
result_label.pack(pady=10)

final_result = tk.Label(root, text="", font=("Arial", 16, "bold"), bg="#f0f0f0")
final_result.pack(pady=10)

# Score Label
score_label = tk.Label(root, text="Your Score: 0   Computer Score: 0",
                       font=("Arial", 14), bg="#f0f0f0")
score_label.pack(pady=20)

# Buttons Frame
frame = tk.Frame(root, bg="#f0f0f0")
frame.pack(pady=20)

# Rock Button
rock_btn = tk.Button(frame, text="🪨 Rock", font=("Arial", 14),
                     width=12, command=lambda: play("Rock"))
rock_btn.grid(row=0, column=0, padx=10)

# Paper Button
paper_btn = tk.Button(frame, text="📄 Paper", font=("Arial", 14),
                      width=12, command=lambda: play("Paper"))
paper_btn.grid(row=0, column=1, padx=10)

# Scissors Button
scissors_btn = tk.Button(frame, text="✂️ Scissors", font=("Arial", 14),
                         width=12, command=lambda: play("Scissors"))
scissors_btn.grid(row=0, column=2, padx=10)

# Run window
root.mainloop()
