# ═══════════════════════════════════════════════════════════
#  TREASURE DROP  —  Week 19  |  Level 2 Python
#  A real 2D game with Python Arcade   ·   STUDENT FILE
#
#  Type the code for each step from the slides.
#  The orange "Add this ..." comment at the top of each
#  code box tells you WHERE to type it.
#
#  (Thonny may say "Unused import" until you type the steps. That's OK!)
# ═══════════════════════════════════════════════════════════

import random
from abc import ABC, abstractmethod
import arcade

WIDTH = 800
HEIGHT = 600
SPEED = 7          # how fast the robot moves
GROUND = 64        # how tall the grass is

# Pictures that come free with Arcade
ROBOT = ":resources:images/animated_characters/robot/robot_idle.png"
GRASS = ":resources:images/tiles/grassMid.png"
COIN = ":resources:images/items/coinGold.png"
GEM = ":resources:images/items/gemBlue.png"
BOMB = ":resources:images/tiles/bomb.png"


# ── Step 3: The Player ────────────────────────────────────
#    Step 5 adds a move() method to this class



# ── Step 6: The FallingThing interface ────────────────────



# ── Step 7: Coin, Gem and Bomb ────────────────────────────



# ── Step 1: The game window ───────────────────────────────
#    class TreasureDrop(arcade.Window)
#    Steps 2 to 10 add more code INSIDE this class



# ── Start the game (keep this at the very bottom) ─────────
# Step 1: remove the # from the next 2 lines
# window = TreasureDrop()
# arcade.run()
