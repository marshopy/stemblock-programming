# ═══════════════════════════════════════════════════════════
#  🌌  STARRY NIGHT  —  Week 18  |  Level 2 Python
#  OOP Review & Importing a Library   ·   COMPLETE VERSION
#
#  Our first program with Python Arcade, a library we install.
#  100 Star objects fall through the night sky, and you fly a
#  UFO left and right with the arrow keys.
#
#  Before you run it: install Arcade in Thonny
#     Tools  →  Manage packages...  →  search "arcade"  →  Install
# ═══════════════════════════════════════════════════════════

import random
import arcade

WIDTH = 800
HEIGHT = 600


# ── Step 4: The Star class ────────────────────────────────
class Star:
    def __init__(self):
        self.x = random.randint(0, WIDTH)
        self.y = random.randint(0, HEIGHT)
        self.size = random.randint(1, 3)

    def draw(self):
        arcade.draw_circle_filled(
            self.x, self.y, self.size, arcade.color.WHITE)

    # Step 6: make the star fall
    def update(self):
        self.y = self.y - self.size
        if self.y < 0:
            self.y = HEIGHT


# ── Step 7: The UFO class ─────────────────────────────────
class UFO:
    def __init__(self):
        self.x = WIDTH / 2
        self.y = 140
        self.change_x = 0

    def draw(self):
        arcade.draw_circle_filled(
            self.x, self.y + 12, 22, arcade.color.SKY_BLUE)
        arcade.draw_ellipse_filled(
            self.x, self.y, 110, 34, arcade.color.SILVER)

    # Step 10: move, but stay on the screen
    def update(self):
        self.x = self.x + self.change_x
        if self.x < 55:
            self.x = 55
        if self.x > WIDTH - 55:
            self.x = WIDTH - 55


# ── Step 2: The window ────────────────────────────────────
class StarryNight(arcade.Window):
    def __init__(self):
        super().__init__(WIDTH, HEIGHT, "Starry Night")
        self.background_color = arcade.color.MIDNIGHT_BLUE

        # Step 5: lots of stars
        self.stars = []
        for _ in range(100):
            self.stars.append(Star())

        # Step 8: the UFO
        self.ufo = UFO()

    # Step 3: draw the moon and the grass
    def on_draw(self):
        self.clear()

        # Step 5: draw every star
        for star in self.stars:
            star.draw()

        # the moon: x, y, radius, color
        arcade.draw_circle_filled(
            650, 470, 50, arcade.color.LIGHT_YELLOW)
        # the grass: left, bottom, width, height, color
        arcade.draw_lbwh_rectangle_filled(
            0, 0, WIDTH, 60, arcade.color.DARK_GREEN)

        # Step 8: draw the UFO
        self.ufo.draw()

    # Step 6 and Step 10: move things 60 times a second
    def on_update(self, delta_time):
        for star in self.stars:
            star.update()
        self.ufo.update()

    # Step 9: the arrow keys
    def on_key_press(self, key, modifiers):
        if key == arcade.key.LEFT:
            self.ufo.change_x = -6
        if key == arcade.key.RIGHT:
            self.ufo.change_x = 6

    def on_key_release(self, key, modifiers):
        if key == arcade.key.LEFT or key == arcade.key.RIGHT:
            self.ufo.change_x = 0


# ── Start the program (keep this at the very bottom) ──────
window = StarryNight()
arcade.run()
