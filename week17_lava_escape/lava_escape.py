# ═══════════════════════════════════════════════════════════
#  🌋  LAVA ESCAPE  —  Week 17  |  Level 2 Python  |  Interfaces
#  COMPLETE VERSION  (run this at the start of Part 2)
#
#  Arrow keys to move.  Grab the gold coins, dodge the lava,
#  touch the green checkpoints and reach the purple exit!
#
#  The big idea: every tile is a different class, but they ALL
#  follow the same Tile interface:  .color  .draw()  .on_touch()
#  The game only ever calls  tile.on_touch(player)  — it never
#  needs to know WHICH kind of tile it is.
# ═══════════════════════════════════════════════════════════

import tkinter as tk
from abc import ABC, abstractmethod

SIZE = 50          # pixels per tile

# .  floor     L  lava     C  coin     K  checkpoint     E  exit
MAP = [
    "...LC.LL.C",
    ".L.L..L..L",
    ".LC..LLK.L",
    ".LLL.L.L..",
    "K..L...LL.",
    "LL.LLL.C..",
    "C..K.L.LL.",
    "LL...L...E",
]
ROWS = len(MAP)
COLS = len(MAP[0])

MOVES = {"Up": (-1, 0), "Down": (1, 0),
         "Left": (0, -1), "Right": (0, 1)}


# ── Step 1: The Player ────────────────────────────────────
class Player:
    def __init__(self, row, col):
        self.row = row
        self.col = col
        self.spawn = (row, col)
        self.coins = 0
        self.lives = 3
        self.escaped = False

    def respawn(self):
        self.row, self.col = self.spawn


# ── Step 2: The Tile interface ────────────────────────────
class Tile(ABC):
    color = "darkslategray"

    def draw(self, canvas, x, y):
        canvas.create_rectangle(x, y, x + SIZE, y + SIZE,
                                fill=self.color)

    @abstractmethod
    def on_touch(self, player):
        pass


# ── Step 3: Floor & Lava ──────────────────────────────────
class Floor(Tile):
    def on_touch(self, player):
        return ""


class Lava(Tile):
    color = "orangered"

    def on_touch(self, player):
        player.lives = player.lives - 1
        player.respawn()
        return "🔥 Ouch! Back to your checkpoint"


# ── Step 4: Coin ──────────────────────────────────────────
class Coin(Tile):
    def __init__(self):
        self.taken = False

    def draw(self, canvas, x, y):
        super().draw(canvas, x, y)
        if not self.taken:
            canvas.create_oval(x+15, y+15, x+35, y+35,
                               fill="gold")

    def on_touch(self, player):
        if self.taken:
            return ""
        self.taken = True
        player.coins = player.coins + 1
        return "🪙 +1 coin!"


# ── Step 5: Checkpoint & Exit ─────────────────────────────
class Checkpoint(Tile):
    color = "limegreen"

    def on_touch(self, player):
        player.spawn = (player.row, player.col)
        return "🚩 Checkpoint saved!"


class Exit(Tile):
    color = "mediumpurple"

    def on_touch(self, player):
        player.escaped = True
        return "🏆 You escaped!"


# ── Step 6: Build the map ─────────────────────────────────
TILE_TYPES = {".": Floor, "L": Lava, "C": Coin,
              "K": Checkpoint, "E": Exit}

grid = []
for line in MAP:
    row = []
    for letter in line:
        kind = TILE_TYPES[letter]
        row.append(kind())
    grid.append(row)

player = Player(0, 0)


# ── Step 7: The window ────────────────────────────────────
window = tk.Tk()
window.title("Lava Escape")
canvas = tk.Canvas(window, width=COLS * SIZE,
                   height=ROWS * SIZE, bg="black")
canvas.pack()
status = tk.Label(window, font=("Arial", 16))
status.pack(pady=8)


# ── Step 8: on_draw() ─────────────────────────────────────
def on_draw():
    canvas.delete("all")
    for r in range(ROWS):
        for c in range(COLS):
            tile = grid[r][c]
            tile.draw(canvas, c * SIZE, r * SIZE)

    x = player.col * SIZE
    y = player.row * SIZE
    canvas.create_oval(x+10, y+10, x+40, y+40,
                       fill="deepskyblue", width=3)

on_draw()


# ── Step 9: show_status() ─────────────────────────────────
def show_status(message):
    if player.escaped:
        text = f"🏆 YOU ESCAPED!  Coins: {player.coins}"
    elif player.lives == 0:
        text = "💀 GAME OVER"
    else:
        hearts = "❤️" * player.lives
        text = f"🪙 {player.coins}   {hearts}   {message}"
    status.config(text=text)

show_status("Use the arrow keys!")


# ── Step 10: on_key_press() ───────────────────────────────
def on_key_press(event):
    game_over = player.escaped or player.lives == 0
    if game_over or event.keysym not in MOVES:
        return
    dr, dc = MOVES[event.keysym]
    row = player.row + dr
    col = player.col + dc
    if 0 <= row < ROWS and 0 <= col < COLS:
        player.row = row
        player.col = col
        tile = grid[row][col]
        message = tile.on_touch(player)
        show_status(message)
        on_draw()

window.bind("<Key>", on_key_press)


# ── Start the game (keep this at the very bottom) ─────────
window.mainloop()
