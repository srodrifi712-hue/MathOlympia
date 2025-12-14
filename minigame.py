import tkinter as tk
import random
import csv
from pathlib import Path

scores_dir = Path("scores")
scores_dir.mkdir(exist_ok=True)

game_files = {
    "+": scores_dir / "addition.csv",
    "-": scores_dir / "subtraction.csv",
    "×": scores_dir / "multiplication.csv",
    "÷": scores_dir / "division.csv",
    "all": scores_dir / "all.csv"
}

class MathArena:
    def __init__(self, root: tk.Tk, game_type: str, on_close=None):
        self.root = root
        self.game_type = game_type
        self.on_close = on_close
        self.score = 0
        self.attempt = 1
        self.window = tk.Toplevel(root)
        self.window.title(f"{self.game_type} Arena")
        self.window.protocol("WM_DELETE_WINDOW", self.close_game)
        self.title_label = tk.Label(self.window, text=f"Welcome to {self.game_type} Arena", font=("Arial", 24, "bold"))
        self.title_label.pack(pady=10)
        self.highscore_label = tk.Label(self.window, text=f"Highscore: {self.get_high_score()}", font=("Arial", 18))
        self.highscore_label.pack(pady=5)
        self.problem_label = tk.Label(self.window, text="", font=("Arial", 20))
        self.problem_label.pack(pady=10)
        self.answer_entry = tk.Entry(self.window, font=("Arial", 18))
        self.answer_entry.pack(pady=5)
        self.answer_entry.bind("<Return>", self.check_answer)
        self.score_label = tk.Label(self.window, text=f"Score: {self.score}", font=("Arial", 18))
        self.score_label.pack(pady=5)
        self.generate_problem()

    def get_high_score(self) -> int:
        file_path = game_files[self.game_type]
        if file_path.exists():
            with open(file_path, newline="") as f:
                reader = csv.DictReader(f)
                max_score = 0
                for row in reader:
                    max_score = max(max_score, int(row["score"]))
                return max_score
        return 0

    def append_score(self, score: int):
        file_path = game_files[self.game_type]
        if not file_path.exists():
            with open(file_path, "w", newline="") as f:
                writer = csv.DictWriter(f, fieldnames=["attempt_number", "score"])
                writer.writeheader()
        with open(file_path, "a", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=["attempt_number", "score"])
            writer.writerow({"attempt_number": self.attempt, "score": score})
        self.attempt += 1

    def generate_problem(self):
        if self.game_type == "+":
            a, b = random.randint(1, 20), random.randint(1, 20)
            self.answer = a + b
            self.problem_label.config(text=f"{a} + {b} = ?")
        elif self.game_type == "-":
            a, b = random.randint(1, 20), random.randint(1, 20)
            self.answer = a - b
            self.problem_label.config(text=f"{a} - {b} = ?")
        elif self.game_type == "×":
            a, b = random.randint(1, 12), random.randint(1, 12)
            self.answer = a * b
            self.problem_label.config(text=f"{a} × {b} = ?")
        elif self.game_type == "÷":
            b = random.randint(1, 12)
            q = random.randint(1, 12)
            a = b * q
            self.answer = q
            self.problem_label.config(text=f"{a} ÷ {b} = ?")
        elif self.game_type == "all":
            op = random.choice(["+", "-", "×", "÷"])
            if op == "+":
                a, b = random.randint(1, 20), random.randint(1, 20)
                self.answer = a + b
                self.problem_label.config(text=f"{a} + {b} = ?")
            elif op == "-":
                a, b = random.randint(1, 20), random.randint(1, 20)
                self.answer = a - b
                self.problem_label.config(text=f"{a} - {b} = ?")
            elif op == "×":
                a, b = random.randint(1, 12), random.randint(1, 12)
                self.answer = a * b
                self.problem_label.config(text=f"{a} × {b} = ?")
            elif op == "÷":
                b = random.randint(1, 12)
                q = random.randint(1, 12)
                a = b * q
                self.answer = q
                self.problem_label.config(text=f"{a} ÷ {b} = ?")
        self.answer_entry.delete(0, tk.END)

    def check_answer(self, event=None):
        try:
            user_answer = float(self.answer_entry.get())
        except ValueError:
            user_answer = None

        if user_answer == self.answer:
            self.score += 5
            self.score_label.config(text=f"Score: {self.score}")
        else:
            self.append_score(self.score)
            self.score = 0
            self.score_label.config(text=f"Score: {self.score}")

        self.highscore_label.config(text=f"Highscore: {self.get_high_score()}")
        self.generate_problem()

    def close_game(self):
        if self.on_close:
            self.on_close()
        self.window.destroy()
