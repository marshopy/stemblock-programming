═══════════════════════════════════════════════════════════
  🌋  LAVA ESCAPE  —  README
  Week 17  |  Level 2 Python  |  Interfaces
═══════════════════════════════════════════════════════════


── WHAT IS THIS? ──────────────────────────────────────────

  Students know classes, self, methods (Week 4) and
  inheritance + super() (Week 7).  Week 17 levels up OOP:

    🤝  Interfaces       a promise: these methods MUST exist
    🎭  Polymorphism     same call → a different result
    🧩  Abstract classes ABC · @abstractmethod
    🦆  Duck typing      hasattr() · AttributeError
    🐍  Python's own     __len__ · __str__

    Part 1  —  One challenge per idea, then Interface or Inside?
               and Will this code work?
    Part 2  —  We build Lava Escape together

  Lava Escape is a tkinter game.  Move with the arrow keys,
  grab the gold coins, dodge the lava, touch the green
  checkpoints and reach the purple exit.

  Every tile is a different class, but they ALL keep the same
  Tile interface:  color · draw() · on_touch(player).
  The game only ever calls  tile.on_touch(player).


── FILES IN THIS FOLDER ───────────────────────────────────

  lava_escape_starter.py ← STUDENT FILE  (open this in Thonny!)
                            MAP, SIZE, ROWS, COLS and MOVES are
                            already there.  Each step has a heading.
                            We type the code together from the slides.

  lava_escape.py         ← COMPLETE GAME
                            Run it at the start of Part 2 so the
                            class can see where we're going.

  review_challenges.py   ← TEACHER FILE
                            Every Part 1 challenge — press F5 to
                            see the real answers.

  teacher_notes.txt      ← TEACHER NOTES  (timing, answers, tips)

  README.txt             ← THIS FILE

  The slides are in  week17-interfaces.pptx


── HOW TO OPEN IN THONNY ──────────────────────────────────

  1. Open Thonny on your computer.
  2. Click  File  →  Open...
  3. Select  lava_escape_starter.py
  4. Type the code for each step from the slides.
  5. Steps 1-6 make classes and the map.  After pressing F5,
     test them by typing in the Shell, for example:
         >>> Tile()
  6. In Step 7 remove the # in front of  window.mainloop()
     at the very bottom.  From then on, F5 opens the game window.


── THE 10 STEPS ───────────────────────────────────────────

  Step 1   The Player          OBJECT        class · __init__ · tuple
  Step 2   The Tile interface  INTERFACE     ABC · @abstractmethod
  Step 3   Floor & Lava        KEEP PROMISE  on_touch(player)
  Step 4   Coin                KEEP PROMISE  override draw() · super()
  Step 5   Checkpoint & Exit   KEEP PROMISE  change the player
  Step 6   Build the map       BUILD         dict of classes
  Step 7   The window          WINDOW        Tk · Canvas · Label
  Step 8   on_draw()           USE           tile.draw() for every tile
  Step 9   show_status()       USE           f-strings · win / lose
  Step 10  on_key_press()      USE           tile.on_touch(player)


── PLAY-TEST IT ───────────────────────────────────────────

  ✅ Try to walk off the edge. You can't!
  ✅ Step on lava. You lose a ❤️ and go back to your checkpoint.
  ✅ Walk over a coin twice. It only counts once.
  ✅ Touch a checkpoint, then lava. You come back THERE!
  ✅ Lose all 3 lives. You see 💀 GAME OVER.
  ✅ Reach the purple exit. 🏆 YOU ESCAPED!


── BONUS CHALLENGES ────────────────────────────────────────

  ⭐    Add a Heart tile that gives you an extra life.
        It's just ONE new class!
  ⭐    Design your own MAP with more coins, more lava and a
        longer path.
  ⭐⭐   Keep the exit locked until you have ALL the coins.
  ⭐⭐   Add a Teleport tile that jumps you to another spot.
  ⭐⭐⭐  Add a Wall tile you can't walk through.
        (Hint: solid = True)
  ⭐⭐⭐  Make a Level 2: when you escape, load a brand-new MAP.


── COMING UP ──────────────────────────────────────────────

  Week 18  OOP review + installing and importing a library
  Week 19  A 2D game with Python Arcade — it uses the same
           on_draw() and on_key_press() names as today!


═══════════════════════════════════════════════════════════
  Have fun — and don't step in the lava!  🌋
═══════════════════════════════════════════════════════════
