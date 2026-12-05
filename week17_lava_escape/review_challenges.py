# ═══════════════════════════════════════════════════════════
#  WEEK 17 — INTERFACES  |  Part 1 challenges  (TEACHER FILE)
#  Press F5 to see the real answer to every challenge slide.
# ═══════════════════════════════════════════════════════════

from abc import ABC, abstractmethod


def title(text):
    print()
    print("──", text, "─" * (40 - len(text)))


# ── Slide 5: What Is an Interface? ────────────────────────
title("Slide 5  What Is an Interface?")


class Sword:
    def use(self):
        return "Slash!"


class Potion:
    def use(self):
        return "Heal +5"


class Shield:
    def use(self):
        return "Block!"


s = Shield()
print(s.use())
print(Potion().use())


# ── Slide 6: One Call, Different Results ──────────────────
title("Slide 6  One Call, Different Results")


class Cat:
    def speak(self):
        return "Meow"


class Cow:
    def speak(self):
        return "Moo"


farm = [Cow(), Cat(), Cow()]
for animal in farm:
    print(animal.speak() * 2)


# ── Slide 7: Duck Typing ──────────────────────────────────
title("Slide 7  Duck Typing")


class Robot:            # NOT related to Sword at all
    def use(self):
        return "Beep!"


class Rock:
    pass


for t in [Sword(), Rock(), Robot()]:
    try:
        print(t.use())
    except AttributeError:
        print("can't use that!")


# ── Slide 8: Making It Official: ABC ──────────────────────
title("Slide 8  Making It Official: ABC")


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


b = Bow()
print(b.use())
print(isinstance(b, Item))


# ── Slide 9: Breaking the Promise ─────────────────────────
title("Slide 9  Breaking the Promise")


class Bomb(Item):
    def boom(self):        # forgot use()!
        return "BOOM"


for kind in [Sword, Bomb, Bow]:
    try:
        thing = kind()
        print(thing.use())
    except TypeError:
        print("broken promise!")


# ── Slide 10: Interfaces Can Share Code ───────────────────
title("Slide 10  Interfaces Can Share Code")


class Item(ABC):
    @abstractmethod
    def use(self):
        pass

    def describe(self):   # normal
        return "Uses: " + self.use()


class Sword(Item):
    def use(self):
        return "Slash!"


class Wand(Item):
    def use(self):
        return "Zap!"

    def describe(self):
        return "Magic! " + self.use()


print(Sword().describe())
print(Wand().describe())


# ── Slide 11: Objects Changing Objects ────────────────────
title("Slide 11  Objects Changing Objects")


class Player:
    def __init__(self):
        self.hp = 10


class Spikes:
    def trigger(self, player):
        player.hp = player.hp - 3


class Heal:
    def trigger(self, player):
        player.hp = player.hp + 5


hero = Player()
for t in [Spikes(), Heal(), Spikes()]:
    t.trigger(hero)
print(hero.hp)
print(type(t).__name__)


# ── Slide 12: Python's Own Interfaces ─────────────────────
title("Slide 12  Python's Own Interfaces")


class Hero:
    def __init__(self, name):
        self.name = name

    def __str__(self):
        return "Hero " + self.name


h = Hero("Ava")
print(h)
print(len(str(h)))


# ── Slide 13: Checking an Interface ───────────────────────
title("Slide 13  Checking an Interface")


class Bow(Item):
    def use(self):
        return "Twang!"


things = [Sword(), "Sword",
          Robot(), Bow(), 42]
uses = 0
items = 0
for t in things:
    if hasattr(t, "use"):
        uses = uses + 1
    if isinstance(t, Item):
        items = items + 1
print(uses, items)


# ── Slide 14: Classes in a Dictionary ─────────────────────
title("Slide 14  Classes in a Dictionary")

TYPES = {"S": Sword, "B": Bow}
row = []
for letter in "SBS":
    kind = TYPES[letter]
    row.append(kind())

print(len(row))
print(row[1].use())
print(type(row[2]).__name__)


# ── Slide 16: Will this code work? ────────────────────────
title("Slide 16  Will this code work?")

# Bug 1 — forgot the promised method
try:
    class Bomb(Item):
        def boom(self):
            return "BOOM"
    b = Bomb()
except TypeError as error:
    print("Bug 1  TypeError:", error)

# Bug 2 — no use() method at all
try:
    class Rock:
        pass
    for t in [Sword(), Rock()]:
        print(t.use())
except AttributeError as error:
    print("Bug 2  AttributeError:", error)

# Bug 3 — forgot self
try:
    class Shield(Item):
        def use():
            return "Block!"
    print(Shield().use())
except TypeError as error:
    print("Bug 3  TypeError:", error)

# Bug 4 — no crash, but forgot the ( )
s = Sword()
print("Bug 4  prints:", s.use)
