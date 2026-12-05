# ═══════════════════════════════════════════════════════════
#  WEEK 18 — OOP REVIEW & IMPORTS
#  Part 1 challenges  ·  TEACHER FILE
#
#  Press F5 to see the real answer to every challenge slide.
#  Each challenge is stored as text, exactly as it is on the slide,
#  and run with exec().  That also keeps Thonny's Assistant from
#  warning about the bugs we make on purpose for the bug slide.
# ═══════════════════════════════════════════════════════════

COMMON = ""

CHALLENGES = [
    ("Slide 5", 'Classes and Objects',
     '''class Dog:
    def __init__(self, name):
        self.name = name
        self.tricks = 0''',
     '''a = Dog("Ace")
b = Dog("Bea")
a.tricks = 5
b.tricks = b.tricks + 1
print(a.name, a.tricks)
print(b.name, b.tricks)'''),
    ("Slide 6", 'Methods Change the Object',
     "",
     '''class Piggy:
    def __init__(self):
        self.coins = 0

    def add(self, amount):
        self.coins = self.coins + amount

bank = Piggy()
for n in [5, 10, 5]:
    bank.add(n)
print(bank.coins)
print(bank.coins > 15)'''),
    ("Slide 7", 'Shared Data and Own Data',
     "",
     '''class Coin:
    value = 10

c1 = Coin()
c2 = Coin()
c2.value = 50
print(c1.value, c2.value)
print(Coin.value)'''),
    ("Slide 8", 'Inheritance and super()',
     "",
     '''class Vehicle:
    def __init__(self, wheels):
        self.wheels = wheels
        self.speed = 0

class Bike(Vehicle):
    def __init__(self):
        super().__init__(2)
        self.speed = 15

b = Bike()
print(b.wheels)
print(b.speed)'''),
    ("Slide 9", 'Overriding Methods',
     '''class Animal:
    def speak(self):
        return "..."

class Cat(Animal):
    def speak(self):
        return "Meow"''',
     '''class Owl(Animal):
    def speak(self):
        return "Hoo"

class Fish(Animal):
    pass

for pet in [Owl(), Fish(), Cat()]:
    print(pet.speak())'''),
    ("Slide 10", 'Objects Inside Objects',
     '''class Player:
    def __init__(self, name):
        self.name = name

class Team:
    def __init__(self):
        self.players = []

    def add(self, name):
        self.players.append(Player(name))''',
     '''team = Team()
for n in ["Ava", "Bo", "Cy"]:
    team.add(n)
print(len(team.players))
print(team.players[1].name)'''),
    ("Slide 11", 'Three Ways to Import',
     "",
     '''import math as m
from math import floor

print(m.sqrt(25) + 1)
print(floor(7.9), m.floor(2.1))'''),
    ("Slide 12", "Using a Library's Class",
     "",
     '''from collections import Counter

word = Counter("banana")
print(word["a"], word["n"])
print(word.most_common(1)[0][0])'''),
    ("Slide 13", 'Inheriting From a Library',
     '''from collections import Counter''',
     '''class Tally(Counter):
    def total_votes(self):
        return sum(self.values())

t = Tally("aabbbc")
print(t.total_votes())
print(t["b"], isinstance(t, Counter))'''),
    ("Slide 14", 'When an Import Fails',
     "",
     '''try:
    import random
    print("random: ready")
    import arcadee
    print("arcade: ready")
except ModuleNotFoundError:
    print("missing a module!")'''),
]

BUGS_SETUP = '''class Hero:
    def __init__(self, name):
        self.name = name
        self.level = 1'''

BUGS = [
    ('Bug 1',
     '''class Cat:
    def __init__(self, name):
        name = name
print(Cat("Tom").name)''',
     "AttributeError — Cat has no attribute 'name'"),
    ('Bug 2',
     '''class Mage(Hero):
    def __init__(self, name):
        self.mana = 10
print(Mage("Ava").name)''',
     "AttributeError — Hero's __init__ never ran"),
    ('Bug 3',
     '''import math
print(sqrt(16))''',
     "NameError — name 'sqrt' is not defined"),
    ('Bug 4  (no crash!)',
     '''from math import pi
pi = 3
print(pi * 2)''',
     'no error — prints 6, not 6.28…'),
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
