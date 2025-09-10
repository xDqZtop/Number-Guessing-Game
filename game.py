import tkinter as tk
from tkinter import messagebox
import random
import os

class NumberGuessingGameGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Number Guessing Game")
        self.root.geometry("450x350")
        self.root.resizable(False, False)
        self.max_attempts = 10
        self.difficulty = "Medium"
        self.reset_game()
        self.create_widgets()
        self.set_icon()

    # Icon
    def set_icon(self):
        if os.path.exists("icon.ico"):
            try:
                self.root.iconbitmap("icon.ico")
            except:
                pass

    # GUI Widgets 
    def create_widgets(self):
        self.title_label = tk.Label(self.root, text="Number Guessing Game", font=("Helvetica", 16), fg="blue")
        self.title_label.pack(pady=10)

        # Difficulty selection
        self.diff_label = tk.Label(self.root, text="Select Difficulty:", font=("Helvetica", 12))
        self.diff_label.pack()
        self.diff_var = tk.StringVar(value=self.difficulty)
        tk.Radiobutton(self.root, text="Easy (1-50)", variable=self.diff_var, value="Easy", command=self.change_difficulty).pack()
        tk.Radiobutton(self.root, text="Medium (1-100)", variable=self.diff_var, value="Medium", command=self.change_difficulty).pack()
        tk.Radiobutton(self.root, text="Hard (1-200)", variable=self.diff_var, value="Hard", command=self.change_difficulty).pack()

        # Attempts and range
        self.attempts_label = tk.Label(self.root, text=f"Attempts left: {self.max_attempts}", font=("Helvetica", 12))
        self.attempts_label.pack(pady=5)
        self.range_label = tk.Label(self.root, text=f"Guess a number between {self.low} and {self.high}", font=("Helvetica", 12))
        self.range_label.pack(pady=5)

        # Entry and buttons
        self.entry = tk.Entry(self.root, font=("Helvetica", 12))
        self.entry.pack(pady=5)
        self.submit_button = tk.Button(self.root, text="Submit Guess", command=self.check_guess)
        self.submit_button.pack(pady=5)
        self.help_button = tk.Button(self.root, text="Help", command=self.show_help)
        self.help_button.pack(pady=5)

        self.feedback_label = tk.Label(self.root, text="", font=("Helvetica", 12))
        self.feedback_label.pack(pady=10)

    # Game Reset 
    def reset_game(self):
        self.set_range_by_difficulty()
        self.secret_number = random.randint(self.low, self.high)
        self.attempts = 0

    def set_range_by_difficulty(self):
        diff = getattr(self, 'diff_var', None)
        if diff:
            diff_value = diff.get()
        else:
            diff_value = self.difficulty

        if diff_value == "Easy":
            self.low, self.high = 1, 50
            self.max_attempts = 10
        elif diff_value == "Medium":
            self.low, self.high = 1, 100
            self.max_attempts = 10
        else:  # Hard
            self.low, self.high = 1, 200
            self.max_attempts = 15

    def change_difficulty(self):
        self.difficulty = self.diff_var.get()
        self.reset_game()
        self.update_labels()

    # Check Guess 
    def check_guess(self):
        guess = self.entry.get().strip()
        if not guess:
            self.feedback_label.config(text="Please enter a number!", fg="red")
            return
        try:
            guess = int(guess)
            if guess < self.low or guess > self.high:
                self.feedback_label.config(text=f"Out of range! ({self.low}-{self.high})", fg="red")
                return
        except ValueError:
            self.feedback_label.config(text="Please enter a valid number!", fg="red")
            return

        self.attempts += 1
        attempts_left = self.max_attempts - self.attempts
        self.attempts_label.config(text=f"Attempts left: {attempts_left}")

        if guess < self.secret_number:
            self.low = max(self.low, guess + 1)
            self.feedback_label.config(text="Too low! Try higher.", fg="orange")
        elif guess > self.secret_number:
            self.high = min(self.high, guess - 1)
            self.feedback_label.config(text="Too high! Try lower.", fg="orange")
        else:
            messagebox.showinfo("🎉 You Win!", f"Congratulations! You guessed the number in {self.attempts} attempts.")
            self.ask_restart()
            return

        self.range_label.config(text=f"Guess a number between {self.low} and {self.high}")
        self.entry.delete(0, tk.END)

        if attempts_left == 0:
            messagebox.showerror("💀 Game Over", f"You're out of attempts! The number was {self.secret_number}.")
            self.ask_restart()

    #Help Menu
    def show_help(self):
        messagebox.showinfo("Help Menu", 
            "How to Play:\n"
            "1. Select a difficulty level (Easy, Medium, Hard).\n"
            "2. Guess the secret number within the given range.\n"
            "3. You have a limited number of attempts.\n"
            "4. The game will tell you if your guess is too high or too low.\n"
            "5. Try to guess the number before running out of attempts!\n"
            "Good luck!"
        )

    #  Restart Game 
    def ask_restart(self):
        play_again = messagebox.askyesno("Play Again?", "Would you like to play again?")
        if play_again:
            self.reset_game()
            self.update_labels()
            self.feedback_label.config(text="")
            self.entry.delete(0, tk.END)
        else:
            self.root.destroy()

    def update_labels(self):
        self.attempts_label.config(text=f"Attempts left: {self.max_attempts}")
        self.range_label.config(text=f"Guess a number between {self.low} and {self.high}")

#Run Game
if __name__ == "__main__":
    root = tk.Tk()
    game = NumberGuessingGameGUI(root)
    root.mainloop()
