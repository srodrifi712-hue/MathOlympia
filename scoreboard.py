import tkinter as tk
import csv
from pathlib import Path

scores_dir = Path("scores")

game_files = {
    "+": scores_dir / "addition.csv",
    "-": scores_dir / "subtraction.csv",
    "×": scores_dir / "multiplication.csv",
    "÷": scores_dir / "division.csv",
    "all": scores_dir / "all.csv"
}

class Scoreboard:
    def __init__(self, root: tk.Tk, game_symbol: str):
        self.root = root
        self.game_symbol = game_symbol
        self.window = tk.Toplevel(root)
        self.window.title(f"{self.game_symbol} Scoreboard")
        self.window.geometry("400x400")

        tk.Label(self.window, text="Scoreboard", font=("Arial", 24, "bold")).pack(pady=10)

        highscore = self.get_high_score()
        self.highscore_label = tk.Label(self.window, text=f"Highscore: {highscore}", font=("Arial", 18))
        self.highscore_label.pack(pady=5)
        self.attempts_frame = tk.Frame(self.window)
        self.attempts_frame.pack(pady=10, anchor="w")
        self.show_attempts()

    def get_high_score(self):
        file_path = game_files[self.game_symbol]
        max_score = 0
        if file_path.exists():
            with open(file_path, newline="") as f:
                reader = csv.DictReader(f)
                for row in reader:
                    max_score = max(max_score, int(row["score"]))
        return max_score

    def show_attempts(self):
        file_path = game_files[self.game_symbol]
        if not file_path.exists():
            tk.Label(self.attempts_frame, text="No attempts yet", anchor="w").pack(fill="x")
            return
        with open(file_path, newline="") as f:
            reader = csv.DictReader(f)
            for row in reader:
                tk.Label(self.attempts_frame, text=f"Attempt {row['attempt_number']}: {row['score']}", anchor="w").pack(fill="x")
