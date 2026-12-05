# ═══════════════════════════════════════════════════════════
#  🌋  LAVA ESCAPE  —  Week 17  |  Level 2 Python  |  Interfaces
#  STUDENT FILE  —  type the code for each step from the slides
#
#  The big idea: every tile is a different class, but they ALL
#  follow the same Tile interface:  .color  .draw()  .on_touch()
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

# arrow key name  →  (change in row, change in column)
MOVES = {"Up": (-1, 0), "Down": (1, 0),
         "Left": (0, -1), "Right": (0, 1)}


# ── Step 1: The Player ────────────────────────────────────
#    class Player  ·  __init__  ·  respawn()



# ── Step 2: The Tile interface ────────────────────────────
#    class Tile(ABC)  ·  draw()  ·  @abstractmethod on_touch()



# ── Step 3: Floor & Lava ──────────────────────────────────
#    two classes that keep the Tile promise



# ── Step 4: Coin ──────────────────────────────────────────
#    __init__  ·  override draw() with super()  ·  on_touch()



# ── Step 5: Checkpoint & Exit ─────────────────────────────
#    on_touch() changes the player



# ── Step 6: Build the map ─────────────────────────────────
#    TILE_TYPES (a dict of classes)  ·  grid  ·  player



# ── Step 7: The window ────────────────────────────────────
#    Tk  ·  Canvas  ·  Label   (then remove the # at the bottom!)



# ── Step 8: on_draw() ─────────────────────────────────────
#    every tile draws itself, then the player



# ── Step 9: show_status() ─────────────────────────────────
#    coins  ·  hearts  ·  win / lose message



# ── Step 10: on_key_press() ───────────────────────────────
#    move  ·  tile.on_touch(player)  ·  window.bind



# ── Start the game (keep this at the very bottom) ─────────
# window.mainloop()        ← Step 7: remove the # in front
