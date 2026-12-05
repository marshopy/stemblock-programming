# ═══════════════════════════════════════════════════════════
#  💰  TREASURE DROP  —  Week 19  |  Level 2 Python
#  A real 2D game with Python Arcade   ·   COMPLETE VERSION
#
#  Move the robot with the LEFT and RIGHT arrow keys.
#  Catch coins (+1) and gems (+5).  Dodge the bombs!
#  You have 3 lives.  When it's GAME OVER, press SPACE.
#
#  Every falling thing keeps the same promise (Week 17!):
#  it has an on_catch(game) method.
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
class Player(arcade.Sprite):
    def __init__(self):
        super().__init__(ROBOT)
        self.center_x = WIDTH / 2
        self.bottom = GROUND

    # Step 5: move, but stay on the screen
    def move(self):
        self.center_x = self.center_x + self.change_x
        if self.left < 0:
            self.left = 0
        if self.right > WIDTH:
            self.right = WIDTH


# ── Step 6: The FallingThing interface ────────────────────
class FallingThing(arcade.Sprite, ABC):
    image = ""     # each child picks a picture

    def __init__(self):
        super().__init__(self.image, scale=0.5)
        self.reset()

    def reset(self):
        self.center_x = random.randint(40, WIDTH - 40)
        self.bottom = random.randint(HEIGHT, HEIGHT * 2)
        self.speed = random.randint(2, 5)

    def fall(self):
        self.center_y = self.center_y - self.speed
        if self.bottom < GROUND:
            self.reset()

    @abstractmethod
    def on_catch(self, game):
        pass


# ── Step 7: Coin, Gem and Bomb ────────────────────────────
class Coin(FallingThing):
    image = COIN
    def on_catch(self, game):
        game.score = game.score + 1


class Gem(FallingThing):
    image = GEM
    def on_catch(self, game):
        game.score = game.score + 5


class Bomb(FallingThing):
    image = BOMB
    def on_catch(self, game):
        game.lives = game.lives - 1


# ── Step 1: The game window ───────────────────────────────
class TreasureDrop(arcade.Window):
    def __init__(self):
        super().__init__(WIDTH, HEIGHT, "Treasure Drop")
        self.background_color = arcade.color.SKY_BLUE
        # Step 10: one text object for the score
        self.score_text = arcade.Text("", 20, HEIGHT - 40,
                                      arcade.color.BLACK, 20)
        self.setup()                    # Step 2

    # Step 2: everything a new game needs
    def setup(self):
        self.grass: arcade.SpriteList = arcade.SpriteList()
        for x in range(0, WIDTH, 64):
            tile = arcade.Sprite(GRASS, scale=0.5)
            tile.center_x = x + 32
            tile.center_y = 32
            self.grass.append(tile)

        # Step 3: the robot
        self.player = Player()

        # Step 8: coins, a gem and bombs
        self.things: arcade.SpriteList = arcade.SpriteList()
        for _ in range(6):
            self.things.append(Coin())
        self.things.append(Gem())
        for _ in range(3):
            self.things.append(Bomb())

        # Step 9: score and lives
        self.score = 0
        self.lives = 3

    def on_draw(self):
        self.clear()
        self.grass.draw()               # Step 2
        self.things.draw()              # Step 8
        arcade.draw_sprite(self.player) # Step 3
        self.score_text.draw()          # Step 10

    # Step 4: the arrow keys
    def on_key_press(self, key, modifiers):
        if key == arcade.key.LEFT:
            self.player.change_x = -SPEED
        if key == arcade.key.RIGHT:
            self.player.change_x = SPEED
        # Step 10: play again
        if key == arcade.key.SPACE and self.lives <= 0:
            self.setup()

    def on_key_release(self, key, modifiers):
        if key == arcade.key.LEFT or key == arcade.key.RIGHT:
            self.player.change_x = 0

    # Step 5: Arcade calls this 60 times a second
    def on_update(self, delta_time):
        # Step 10: show the score, or GAME OVER
        if self.lives <= 0:
            self.score_text.text = "GAME OVER!  Press SPACE"
            return
        text = f"Score: {self.score}   Lives: {self.lives}"
        self.score_text.text = text

        self.player.move()              # Step 5

        # Step 8: let it rain treasure
        for thing in self.things:
            thing.fall()

        # Step 9: did the robot catch anything?
        hits = arcade.check_for_collision_with_list(
            self.player, self.things)
        for thing in hits:
            thing.on_catch(self)
            thing.reset()


# ── Start the game (keep this at the very bottom) ─────────
window = TreasureDrop()
arcade.run()
