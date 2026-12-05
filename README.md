# 🧋 STEM Block Programming Class

Python projects for Level 2 students.

## Week 12 — Boba Memory Match Game
A fill-in-the-gap tkinter card-matching game.
Students complete 4 functions to make the game fully playable.

**Files:**
- `game.py` — Student version (4 gaps to fill in)
- `solution.py` — Teacher solution (do not share with students)
- `hints.txt` — Tiered hints for each gap
- `README.txt` — How to open in Thonny + bonus challenges

## Week 13 — Boba Trivia Rush
A timed fill-in-the-gap tkinter quiz game: pick the right price before the timer runs out.
Students complete 6 functions. Introduces dictionaries, `random.sample` and a countdown timer.

**Files:**
- `game.py` — Student version (6 gaps to fill in)
- `solution.py` — Teacher solution (do not share with students)
- `hints.txt` — Tiered hints for each gap
- `README.txt` — How to open in Thonny + bonus challenges
- `teacher_notes.txt` — Per-gap teaching notes and common mistakes

## Week 14 — Pocket Pet (The Big Review)
A review of every Level 2 concept for new and returning students, followed by a
text-based virtual pet game the class builds together, step by step, in the Thonny Shell.
Covers variables, input, f-strings, if/elif/else, loops, functions, lists,
dictionaries, random, and classes.

**Files:**
- `pocket_pet_starter.py` — Student file (step headings only; type along with the slides)
- `pocket_pet.py` — Complete version
- `review_challenges.py` — Every review challenge from the slides, runnable to show the answers
- `README.txt` — How to open in Thonny, the 10 steps, bonus challenges
- `teacher_notes.txt` — Timing, answers, and common mistakes per step

## Week 15 — Boba Order Tracker
A code-together tkinter app focused on lists and dictionaries: track drink orders,
total sales, drink counts and the best seller. The teacher and class fill in
5 gaps together (I do → we do → you do).

**Files:**
- `game.py` — Student version (5 gaps to fill in)
- `solution.py` — Teacher solution (do not share with students)
- `hints.txt` — Tiered hints for each gap
- `README.txt` — How to open in Thonny + bonus challenges
- `teacher_notes.txt` — Quiz answers, how to run the code-together, per-gap notes

## Week 16 — Crash-Proof Character Creator (Advanced Types, Conversion & Validation)
Builds on the Level 1 basics: tuples, sets and nested data; converting between types
(including the `bool("False")` trap); and validating input with `isinstance()`, string checks,
`try` / `except` and the validation loop. The class then builds a Character Creator that
never crashes, type-checks the finished hero, and saves and loads it as text.

**Files:**
- `character_creator_starter.py` — Student file (step headings only; type along with the slides)
- `character_creator.py` — Complete version
- `review_challenges.py` — Every challenge from the slides, runnable to show the answers
- `README.txt` — How to open in Thonny, the 10 steps, bonus challenges
- `teacher_notes.txt` — Timing, answers, and common mistakes per step

## Week 17 — Lava Escape (Interfaces)
An interface is a promise: every class like this has *these* methods. Covers polymorphism,
duck typing with `hasattr()`, abstract base classes (`ABC`, `@abstractmethod`) and Python's own
interfaces (`__len__`, `__str__`). The class then builds Lava Escape, a tkinter grid game where
every tile (floor, lava, coin, checkpoint, exit) is a different class that keeps the same `Tile`
interface, so one line, `tile.on_touch(hero)`, runs them all. Sets up Python Arcade in Weeks 18–19.

**Files:**
- `lava_escape_starter.py` — Student file (map and step headings; type along with the slides)
- `lava_escape.py` — Complete game
- `review_challenges.py` — Every challenge from the slides, runnable to show the answers
- `README.txt` — How to open in Thonny, the 10 steps, bonus challenges
- `teacher_notes.txt` — Timing, answers, and common mistakes per step

## Week 18 — Starry Night (OOP Review & Imports)
A full OOP review (classes and objects, methods, shared vs own data, inheritance and `super()`,
overriding, objects inside objects), then importing libraries: `import x`, `from x import y`,
`import x as z`, using and inheriting from a library's class, and `ModuleNotFoundError`.
The class installs Python Arcade in Thonny (Tools → Manage packages) and builds Starry Night:
a window that inherits from `arcade.Window`, 100 falling `Star` objects and a UFO flown with the arrow keys.
Needs Thonny 4+ (Python 3.10+) for Arcade 3.

**Files:**
- `starry_night_starter.py` — Student file (imports, sizes and step headings; type along with the slides)
- `starry_night.py` — Complete program
- `review_challenges.py` — Every challenge from the slides, runnable to show the answers
- `README.txt` — Installing Arcade, the 10 steps, bonus challenges
- `teacher_notes.txt` — Timing, answers, and common mistakes per step

## Week 19 — Treasure Drop (Making a Real Game with Python Arcade)
Sprites, SpriteLists, `change_x`, `on_update`, key press and release, collisions and `arcade.Text`.
The class builds Treasure Drop: a robot catches falling coins and gems and dodges bombs, with score,
lives, game over and play again. Every falling thing inherits from a `FallingThing(arcade.Sprite, ABC)`
interface, so one line, `thing.on_catch(self)`, handles them all. Uses Arcade's built-in `:resources:` pictures.

**Files:**
- `treasure_drop_starter.py` — Student file (imports, sizes, picture names and step headings)
- `treasure_drop.py` — Complete game
- `review_challenges.py` — Every challenge from the slides, runnable to show the answers
- `README.txt` — How to play and build it, the 10 steps, bonus challenges
- `teacher_notes.txt` — Timing, answers, and common mistakes per step
