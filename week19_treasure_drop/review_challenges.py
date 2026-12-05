# ═══════════════════════════════════════════════════════════
#  WEEK 19 — MAKING A REAL GAME
#  Part 1 challenges  ·  TEACHER FILE
#
#  Press F5 to see the real answer to every challenge slide.
#  Each challenge is stored as text, exactly as it is on the slide,
#  and run with exec().  That also keeps Thonny's Assistant from
#  warning about the bugs we make on purpose for the bug slide.
# ═══════════════════════════════════════════════════════════

import arcade

# arcade.Text needs a window, so we open a small hidden one.
window = arcade.Window(200, 200, "Review", visible=False)

COMMON = '''import arcade
from abc import ABC, abstractmethod
COIN = ":resources:images/items/coinGold.png"
ROBOT = ":resources:images/animated_characters/robot/robot_idle.png"'''

CHALLENGES = [
    ("Slide 5", "Arcade's x and y",
     "",
     '''HEIGHT = 600
y = 100
for i in range(3):
    y = y + 150
print(y)
print(y > HEIGHT / 2)'''),
    ("Slide 6", 'Sprites: Pictures That Move',
     "",
     '''coin = arcade.Sprite(COIN, scale=0.25)
coin.center_x = 100
coin.center_x = coin.center_x + 50
print(coin.center_x)
print(coin.width)'''),
    ("Slide 7", 'Moving With change_x',
     "",
     '''bug = arcade.Sprite(COIN)
bug.center_y = 500
bug.change_y = -20
for i in range(4):
    bug.update()
print(bug.center_y)
print(bug.center_y < 500)'''),
    ("Slide 8", 'Sprite Lists',
     "",
     '''bag = arcade.SpriteList()
for i in range(4):
    bag.append(arcade.Sprite(COIN))

bag[0].remove_from_sprite_lists()
bag[0].remove_from_sprite_lists()
print(len(bag))
print(len(bag) * 10)'''),
    ("Slide 9", 'on_update: 60 Times a Second',
     "",
     '''y = 600
speed = 3
for frame in range(60):     # 1 second
    y = y - speed
print(y)
print(60 * speed, "pixels a second")'''),
    ("Slide 10", 'Key Press and Key Release',
     "",
     '''x = 400
change_x = 0

change_x = 7          # RIGHT pressed
for frame in range(10):
    x = x + change_x
change_x = 0          # RIGHT let go
for frame in range(5):
    x = x + change_x
print(x)'''),
    ("Slide 11", 'Did They Touch?',
     '''robot = arcade.Sprite(ROBOT)
robot.position = (100, 100)''',
     '''coins = arcade.SpriteList()
for x in [100, 400, 105]:
    c = arcade.Sprite(COIN, scale=0.5)
    c.position = (x, 100)
    coins.append(c)

hits = arcade.check_for_collision_with_list(
    robot, coins)
print(len(hits))'''),
    ("Slide 12", 'Your Own Sprite Class',
     '''class Coin(arcade.Sprite):
    def __init__(self):
        super().__init__(COIN, scale=0.5)
        self.value = 1

c = Coin()''',
     '''class BigCoin(Coin):
    def __init__(self):
        super().__init__()
        self.value = 10
        self.scale = 1

b = BigCoin()
print(b.value + c.value)
print(b.width)'''),
    ("Slide 13", 'Falling Things Keep a Promise',
     '''class Falling(arcade.Sprite, ABC):
    @abstractmethod
    def on_catch(self, game):
        pass

class Gem(Falling):
    def on_catch(self, game):
        game.score = game.score + 5''',
     '''class Rock(Falling):
    def on_catch(self, game):
        game.lives = game.lives - 1

class Game:            # a pretend game
    score = 0
    lives = 3

g = Game()
Gem(COIN).on_catch(g)
Rock(COIN).on_catch(g)
Gem(COIN).on_catch(g)
print(g.score, g.lives)'''),
    ("Slide 14", 'Words on the Screen',
     "",
     '''t = arcade.Text("Score: 0", 20, 560)
score = 0
for coin in range(3):
    score = score + 1
    t.text = f"Score: {score}"
print(t.text)
print(t.x, t.y)'''),
]

BUGS_SETUP = '''class Coin(arcade.Sprite):
    def __init__(self):
        super().__init__(COIN, scale=0.5)'''

BUGS = [
    ('Bug 1',
     '''coin = arcade.Sprite(
    ":resources:images/items/coinGld.png")''',
     'FileNotFoundError — the picture name has a typo'),
    ('Bug 2',
     '''def on_key_press(self, key):
    if key == arcade.key.LEFT:
        self.player.change_x = -7''',
     'TypeError when you press a key — modifiers is missing'),
    ('Bug 3',
     '''coins = arcade.SpriteList()
coins.append(Coin)''',
     'TypeError — Coin without ( ) is the class, not a sprite'),
    ('Bug 4  (no crash!)',
     '''def on_draw(self):
    self.coins.draw()
    arcade.draw_sprite(self.player)''',
     'no error — but old pictures smear across the screen'),
]

def run(*parts):
    """Run some code in a fresh, empty namespace."""
    namespace: dict = {}
    for part in parts:
        exec(part, namespace)


def heading(left, right):
    print()
    print("──", left, " ", right, "─" * max(3, 44 - len(left) - len(right)))


for number, name, setup, code in CHALLENGES:
    heading(number, name)
    run(COMMON, setup, code)

heading("Slide 16", "Will this code work?")
for name, code, answer in BUGS:
    print(name)
    try:
        run(COMMON, BUGS_SETUP, code)
        print("   (no error when this code runs)")
    except Exception as error:
        print("  ", type(error).__name__ + ":", str(error).splitlines()[0])
    print("   Slide answer:", answer)

window.close()
