═══════════════════════════════════════════════════════════
  🌌  STARRY NIGHT  —  README
  Week 18  |  Level 2 Python  |  OOP Review & Imports
═══════════════════════════════════════════════════════════


── WHAT IS THIS? ──────────────────────────────────────────

  Part 1  —  A full OOP review, then importing libraries:
             classes and objects, methods, shared vs own data,
             inheritance and super(), overriding, objects inside
             objects, three ways to import, using and inheriting
             from a library's class, and ModuleNotFoundError.

  Part 2  —  We install Python Arcade (a real 2D game library)
             and build Starry Night together: 100 Star objects
             fall through the night sky, and you fly a UFO left
             and right with the arrow keys.

  Our window is a child of arcade.Window — a class someone else
  wrote.  Arcade calls our on_draw(), on_update() and
  on_key_press() for us.


── BEFORE CLASS ───────────────────────────────────────────

  Arcade must be installed on every computer:
      Thonny  →  Tools  →  Manage packages...
      type  arcade  →  Search  →  click arcade  →  Install

  Arcade 3 needs Python 3.10 or newer.  Thonny 4 comes with
  Python 3.10, so it works (check with Help → About Thonny).

  If Manage packages doesn't work:
      Tools  →  Open system shell...  →  pip install arcade


── FILES IN THIS FOLDER ───────────────────────────────────

  starry_night_starter.py ← STUDENT FILE  (open this in Thonny!)
                             The imports, WIDTH and HEIGHT are
                             already there.  Each step has a heading.

  starry_night.py         ← COMPLETE VERSION
                             Run it at the start of Part 2.

  review_challenges.py    ← TEACHER FILE
                             Every Part 1 challenge — press F5 to
                             see the real answers.

  teacher_notes.txt       ← TEACHER NOTES  (timing, answers, tips)

  README.txt              ← THIS FILE

  The slides are in  week18-oop-review-and-imports.pptx


── HOW IT WORKS IN THONNY ─────────────────────────────────

  1. Open starry_night_starter.py.
  2. Type the code for each step from the slides.  The orange
     comment at the top of each code box (➕ ...) says WHERE.
  3. From Step 2, pressing F5 opens the window.  CLOSE the
     window before you press F5 again.  The Shell only works
     again after the window is closed.


── THE 10 STEPS ───────────────────────────────────────────

  Step 1   Install Arcade      INSTALL   get the library into Thonny
  Step 2   Open a window       INHERIT   class StarryNight(arcade.Window)
  Step 3   Moon and grass      DRAW      on_draw() · x, y and colors
  Step 4   The Star class      CLASS     __init__ · random · draw()
  Step 5   Lots of stars       OBJECTS   a list of 100 Star objects
  Step 6   Falling stars       UPDATE    update() · on_update()
  Step 7   The UFO class       CLASS     two shapes make one UFO
  Step 8   Add the UFO         OBJECTS   the window has a UFO
  Step 9   Arrow keys          KEYS      on_key_press · on_key_release
  Step 10  Fly the UFO         UPDATE    move, but stay on the screen


── TRY IT OUT ─────────────────────────────────────────────

  ✅ Hold the left arrow. The UFO stops at the edge.
  ✅ Tap the right arrow. The UFO moves a little bit.
  ✅ A star that falls off the bottom comes back at the top.
  ✅ Big stars fall faster than small ones.
  ✅ Change 100 to 300 in Step 5. Wow!
  ✅ Change the moon to arcade.color.ORANGE.


── BONUS CHALLENGES ────────────────────────────────────────

  ⭐    Make the sky busier with 300 stars.
  ⭐    Give the moon a new color, or add a second moon.
  ⭐⭐   Let the UFO fly up and down too (use change_y).
  ⭐⭐   Make some stars yellow: pick a random color in Star.
  ⭐⭐⭐  Add a Cloud class that floats slowly across the sky.
  ⭐⭐⭐  Press SPACE to beam: draw a triangle under the UFO.


── COMING UP ──────────────────────────────────────────────

  Week 19  Treasure Drop — a real Arcade game with sprites,
           collisions, a score and lives.


═══════════════════════════════════════════════════════════
  Have fun — and fly safe!  🛸
═══════════════════════════════════════════════════════════
