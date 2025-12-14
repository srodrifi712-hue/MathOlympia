class Player:
    def __init__(self, canvas, size, x, y, on_move_callback=None):
        self.canvas = canvas
        self.size = size
        self.x = x
        self.y = y
        self.on_move_callback = on_move_callback
        self.rect = self.canvas.create_rectangle(self.x, self.y, self.x + size, self.y + size, fill="black")

    def move(self, dx, dy):
        self.x += dx
        self.y += dy
        self.canvas.coords(self.rect, self.x, self.y, self.x + self.size, self.y + self.size)
        if self.on_move_callback:
            self.on_move_callback(self)

    def move_up(self, event=None):
        self.move(0, -self.size)

    def move_down(self, event=None):
        self.move(0, self.size)

    def move_left(self, event=None):
        self.move(-self.size, 0)

    def move_right(self, event=None):
        self.move(self.size, 0)
