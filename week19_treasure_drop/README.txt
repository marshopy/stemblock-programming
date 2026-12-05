═══════════════════════════════════════════════════════════
  💰  TREASURE DROP  —  README
  Week 19  |  Level 2 Python  |  Making a Real Game (Arcade)
═══════════════════════════════════════════════════════════


── WHAT IS THIS? ──────────────────────────────────────────

  Part 1  —  The Arcade toolkit: x and y, Sprites, change_x,
             SpriteLists, on_update, key press & release,
             collisions, our own Sprite classes, an interface for
             falling things, and Text objects.

  Part 2  —  We build Treasure Drop together.  A robot runs along
             the grass.  Coins (+1), a gem (+5) and bombs fall
             from the sky.  Catch the treasure, dodge the bombs,
             keep your 3 lives.  GAME OVER?  Press SPACE.

  Every falling thing keeps the same promise (Week 17):
  it has an on_catch(game) method.  So ONE line —
  thing.on_catch(self) — handles coins, gems AND bombs.


── BEFORE CLASS ───────────────────────────────────────────

  Arcade must still be installed (we installed it in Week 18):
      Thonny  →  Tools  →  Manage packages...  →  arcade

  All the pictures (robot, grass, coin, gem, bomb) come free
  inside Arcade — nothing to download.


── FILES IN THIS FOLDER ───────────────────────────────────

  treasure_drop_starter.py ← STUDENT FILE  (open this in Thonny!)
                              The imports, sizes and picture names
                              are already there.  Each step has a
                              heading.

  treasure_drop.py         ← COMPLETE GAME
                              Run it at the start of Part 2.

  review_challenges.py     ← TEACHER FILE
                              Every Part 1 challenge — press F5 to
                              see the real answers.

  teacher_notes.txt        ← TEACHER NOTES  (timing, answers, tips)

  README.txt               ← THIS FILE

  The slides are in  week19-arcade-treasure-drop.pptx


── HOW IT WORKS IN THONNY ─────────────────────────────────

  1. Open treasure_drop_starter.py.
  2. Type the code for each step from the slides.  The orange
     comment at the top of each code box (➕ ...) says WHERE.
  3. Press F5 to play.  CLOSE the game window before you press
     F5 again.


── THE 10 STEPS ───────────────────────────────────────────

  Step 1   The game window          WINDOW        a child of arcade.Window
  Step 2   The grass                SPRITES       a SpriteList of grass tiles
  Step 3   The robot                SPRITES       class Player(arcade.Sprite)
  Step 4   Arrow keys               KEYS          on_key_press · on_key_release
  Step 5   Move the robot           UPDATE        move() · on_update()
  Step 6   The FallingThing         INTERFACE     reset() · fall() · the promise
           interface
  Step 7   Coin, Gem and Bomb       KEEP PROMISE  each one writes on_catch()
  Step 8   Let it rain              SPRITES       a SpriteList of treasure
  Step 9   Catch!                   COLLIDE       check_for_collision_with_list
  Step 10  Score and game over      TEXT          arcade.Text · play again


── PLAY-TEST IT ───────────────────────────────────────────

  ✅ Walk into the left wall. The robot stops at the edge.
  ✅ Catch a coin. Your score goes up by 1.
  ✅ Catch the blue gem. That's 5 points!
  ✅ Touch a bomb. You lose a life.
  ✅ Lose all 3 lives. You see GAME OVER.
  ✅ Press SPACE. A brand-new game starts!


── BONUS CHALLENGES ────────────────────────────────────────

  ⭐    Make it harder: add more bombs, or a second gem.
  ⭐    Swap the robot for the zombie picture.
  ⭐⭐   Add a Heart that gives an extra life. Just ONE new class!
  ⭐⭐   Make things fall faster as your score goes up.
  ⭐⭐⭐  Keep a high score that stays when you press SPACE.
  ⭐⭐⭐  Play a sound when you catch a coin.


── KEEP EXPLORING ─────────────────────────────────────────

  api.arcade.academy    Arcade's website: example games and a
                        step-by-step platformer tutorial
  learn.arcade.academy  a free book that teaches Python with Arcade


═══════════════════════════════════════════════════════════
  Have fun — and watch out for bombs!  💣
═══════════════════════════════════════════════════════════
