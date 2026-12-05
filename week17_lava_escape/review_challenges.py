# ═══════════════════════════════════════════════════════════
#  WEEK 17 — INTERFACES
#  Part 1 challenges  ·  TEACHER FILE
#
#  Press F5 to see the real answer to every challenge slide.
#  Each challenge is stored as text, exactly as it is on the slide,
#  and run with exec().  That also keeps Thonny's Assistant from
#  warning about the bugs we make on purpose for the bug slide.
# ═══════════════════════════════════════════════════════════

COMMON = ""

CHALLENGES = [
    ("Slide 5", 'What Is an Interface?',
     '''class Sword:
    def use(self):
        return "Slash!"

class Potion:
    def use(self):
        return "Heal +5"''',
     '''class Shield:
    def use(self):
        return "Block!"

s = Shield()
print(s.use())
print(Potion().use())'''),
    ("Slide 6", 'One Call, Different Results',
     "",
     '''class Cat:
    def speak(self):
        return "Meow"

class Cow:
    def speak(self):
        return "Moo"

farm = [Cow(), Cat(), Cow()]
for animal in farm:
    print(animal.speak() * 2)'''),
    ("Slide 7", 'Duck Typing',
     '''class Sword:
    def use(self):
        return "Slash!"

class Robot:
    def use(self):
        return "Beep!"

class Rock:
    pass''',
     '''for t in [Sword(), Rock(), Robot()]:
    try:
        print(t.use())
    except AttributeError:
        print("can't use that!")'''),
    ("Slide 8", 'Making It Official: ABC',
     '''from abc import ABC, abstractmethod

class Item(ABC):
    @abstractmethod
    def use(self):
        pass''',
     '''class Bow(Item):
    def use(self):
        return "Twang!"

b = Bow()
print(b.use())
print(isinstance(b, Item))'''),
    ("Slide 9", 'Breaking the Promise',
     '''from abc import ABC, abstractmethod

class Item(ABC):
    @abstractmethod
    def use(self):
        pass

class Sword(Item):
    def use(self):
        return "Slash!"

class Bow(Item):
    def use(self):
        return "Twang!"

class Bomb(Item):
    def boom(self):
        return "BOOM"''',
     '''for kind in [Sword, Bomb, Bow]:
    try:
        thing = kind()
        print(thing.use())
    except TypeError:
        print("broken promise!")'''),
    ("Slide 10", 'Interfaces Can Share Code',
     '''from abc import ABC, abstractmethod

class Item(ABC):
    @abstractmethod
    def use(self):
        pass

    def describe(self):
        return "Uses: " + self.use()

class Sword(Item):
    def use(self):
        return "Slash!"''',
     '''class Wand(Item):
    def use(self):
        return "Zap!"

    def describe(self):
        return "Magic! " + self.use()

print(Sword().describe())
print(Wand().describe())'''),
    ("Slide 11", 'Objects Changing Objects',
     '''class Player:
    def __init__(self):
        self.hp = 10

class Spikes:
    def trigger(self, player):
        player.hp = player.hp - 3''',
     '''class Heal:
    def trigger(self, player):
        player.hp = player.hp + 5

hero = Player()
for t in [Spikes(), Heal(), Spikes()]:
    t.trigger(hero)
print(hero.hp)
print(type(t).__name__)'''),
    ("Slide 12", "Python's Own Interfaces",
     "",
     '''class Hero:
    def __init__(self, name):
        self.name = name

    def __str__(self):
        return "Hero " + self.name

h = Hero("Ava")
print(h)
print(len(str(h)))'''),
    ("Slide 13", 'Checking an Interface',
     '''from abc import ABC, abstractmethod

class Item(ABC):
    @abstractmethod
    def use(self):
        pass

class Sword(Item):
    def use(self):
        return "Slash!"

class Bow(Item):
    def use(self):
        return "Twang!"

class Robot:
    def use(self):
        return "Beep!"''',
     '''things = [Sword(), "Sword",
          Robot(), Bow(), 42]
uses = 0
items = 0
for t in things:
    if hasattr(t, "use"):
        uses = uses + 1
    if isinstance(t, Item):
        items = items + 1
print(uses, items)'''),
    ("Slide 14", 'Classes in a Dictionary',
     '''from abc import ABC, abstractmethod

class Item(ABC):
    @abstractmethod
    def use(self):
        pass

class Sword(Item):
    def use(self):
        return "Slash!"

class Bow(Item):
    def use(self):
        return "Twang!"''',
     '''TYPES = {"S": Sword, "B": Bow}
row = []
for letter in "SBS":
    kind = TYPES[letter]
    row.append(kind())

print(len(row))
print(row[1].use())
print(type(row[2]).__name__)'''),
]

BUGS_SETUP = '''from abc import ABC, abstractmethod

class Item(ABC):
    @abstractmethod
    def use(self):
        pass

class Sword(Item):
    def use(self):
        return "Slash!"

class Bow(Item):
    def use(self):
        return "Twang!"'''

BUGS = [
    ('Bug 1',
     '''class Bomb(Item):
    def boom(self):
        return "BOOM"
b = Bomb()''',
     'TypeError — Bomb never wrote use()'),
    ('Bug 2',
     '''class Rock:
    pass
for t in [Sword(), Rock()]:
    print(t.use())''',
     'AttributeError — Slash! prints, then Rock has no use()'),
    ('Bug 3',
     '''class Shield(Item):
    def use():
        return "Block!"
print(Shield().use())''',
     'TypeError — use() takes 0 arguments but 1 was given'),
    ('Bug 4  (no crash!)',
     '''s = Sword()
print(s.use)''',
     'no error — prints <bound method Sword.use …>'),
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
