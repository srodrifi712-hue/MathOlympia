import tkinter as tk
from pathlib import Path
import csv
from player import Player
from minigame import MathArena
from scoreboard import Scoreboard

window_width = 1000
window_height = 500
grid_size = 50
building_size = 2

scores_dir = Path("scores")
scores_dir.mkdir(exist_ok=True)

buildings = [
    {"pos": (3, 4), "symbol": "+"},
    {"pos": (10, 2), "symbol": "-"},
    {"pos": (12, 6), "symbol": "×"},
    {"pos": (6, 8), "symbol": "÷"},
    {"pos": (15, 3), "symbol": "all"}
]

scorebox_cols = [4, 7, 10, 13, 16]
scorebox_symbols = ["+", "-", "×", "÷", "all"]

game_csv_files = {
    "+": scores_dir / "addition.csv",
    "-": scores_dir / "subtraction.csv",
    "×": scores_dir / "multiplication.csv",
    "÷": scores_dir / "division.csv",
    "all": scores_dir / "all.csv"
}

class MiniMapApp:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("Mini Map Adventure")
        self.canvas = tk.Canvas(root, width=window_width, height=window_height, bg="white")
        self.canvas.pack()

        self.draw_grid()
        self.place_scoreboxes()
        self.place_buildings()

        self.player = Player(
            self.canvas,
            grid_size,
            grid_size * 5,
            grid_size * 5,
            on_move_callback=self.on_player_move
        )
        self.bind_keys()

    def draw_grid(self):
        for x in range(0, window_width, grid_size):
            self.canvas.create_line(x, 0, x, window_height, fill="lightgray")
        for y in range(0, window_height, grid_size):
            self.canvas.create_line(0, y, window_width, y, fill="lightgray")

    def get_high_score(self, game_symbol):
        file_path = game_csv_files[game_symbol]
        if file_path.exists():
            with open(file_path, newline="") as f:
                reader = csv.DictReader(f)
                max_score = 0
                for row in reader:
                    max_score = max(max_score, int(row["score"]))
                return max_score
        return 0

    def place_scoreboxes(self):
        self.scoreboxes = []
        size = grid_size
        for col, sym in zip(scorebox_cols, scorebox_symbols):
            x1 = col * grid_size
            y1 = 0
            x2 = x1 + size
            y2 = y1 + size

            hs = self.get_high_score(sym)
            if hs <= 50:
                color = "#cd7f32"  # bronze
            elif hs <= 100:
                color = "#c0c0c0"  # silver
            else:
                color = "#ffd700"  # gold

            box = self.canvas.create_rectangle(x1, y1, x2, y2, fill=color)
            self.scoreboxes.append(box)

            cx = x1 + size / 2
            cy = y1 + size / 2
            self.canvas.create_text(cx, cy, text=sym, fill="white", font=("Arial", 18, "bold"))

    def update_scoreboxes(self):
        for box_id, sym in zip(self.scoreboxes, scorebox_symbols):
            hs = self.get_high_score(sym)
            if hs <= 50:
                color = "#cd7f32"
            elif hs <= 100:
                color = "#c0c0c0"
            else:
                color = "#ffd700"
            self.canvas.itemconfig(box_id, fill=color)

    def place_buildings(self):
        self.buildings_rects = []
        for b in buildings:
            col, row = b["pos"]
            x1 = col * grid_size
            y1 = row * grid_size
            x2 = x1 + building_size * grid_size
            y2 = y1 + building_size * grid_size
            rect = self.canvas.create_rectangle(x1, y1, x2, y2, fill="brown")
            self.buildings_rects.append(rect)

            cx = x1 + (x2 - x1) / 2
            cy = y1 + (y2 - y1) / 2
            self.canvas.create_text(cx, cy, text=b["symbol"], fill="white", font=("Arial", 20, "bold"))

    def bind_keys(self):
        self.root.bind("<Up>", self.player.move_up)
        self.root.bind("<Down>", self.player.move_down)
        self.root.bind("<Left>", self.player.move_left)
        self.root.bind("<Right>", self.player.move_right)

    def on_player_move(self, player):
        px, py = player.x, player.y

        for b in buildings:
            col, row = b["pos"]
            bx, by = col * grid_size, row * grid_size
            bsize = building_size * grid_size
            if bx <= px < bx + bsize and by <= py < by + bsize:
                MathArena(self.root, b["symbol"], on_close=self.update_scoreboxes)
                return

        size = grid_size
        for col, sym in zip(scorebox_cols, scorebox_symbols):
            x1 = col * grid_size
            y1 = 0
            x2 = x1 + size
            y2 = y1 + size
            if x1 <= px < x2 and y1 <= py < y2:
                Scoreboard(self.root, sym)
                return

if __name__ == "__main__":
    root = tk.Tk()
    app = MiniMapApp(root)
    root.mainloop()
