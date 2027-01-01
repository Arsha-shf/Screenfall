# Screenfall (working title): Design and build plan v7

> Your desktop is being deleted. Climb out before the Recycle Bin gets you.

All numbers are **starting values to tune**.

**Contents:** Part 1 is how to work (for the AI), Part 2 is the game design, Part 3 is the project structure and tasks.

## Part 1: How to work (read this first)
- Build **one step at a time**, following section 13 and the task list in Part 3.
- After each step, stop. Say what was built, how to run it and what a person should test. Wait for approval.
- Only a person can decide that something is fun, looks right or feels fair. Never tick those off yourself.
- Don't add features. A new idea must replace something, so ask first.
- Take tuning numbers from `config/tuning.toml`, not from code.
- Write route, physics and tide tests before or with the code, and run them after every change.
- If the design is unclear or contradicts itself, ask. Don't guess.
- Never commit or save real screenshots.

## Part 2: Game design

## 1. Concept
A desktop platformer built from a screenshot of your own screen. Your screen is torn into platforms, and a hungry Recycle Bin rises from below. You are a tiny drawing climbing to the ✕.

- **Purpose:** portfolio piece and learning
- **Platforms:** Windows first
- **Players:** 1
- **Goal:** people ask "How did you even build that?"
- Real files are never touched. The game only uses an image of the screen.

### Pillars
1. **It is clearly MY screen.**
2. **Small hero, huge chaos.**
3. **Always fair.** Every level can be finished.
4. **Instant retry.**
5. **Funny, not scary.**

### Boundaries
One screen, one level type, one hazard. The player runs, jumps and zooms. A new idea must replace something, not add to it.

### The three wow moments
Polish these before anything else.
1. **The betrayal.** The game shows your screenshot full screen, exactly like your real desktop. Nothing happens for a second. Then the icon nearest your mouse pointer twitches, and the screen tears apart.
2. **The collapse.** On the last floor, your desktop falls away behind you.
3. **The repair.** Everything flies home, and your tiny drawing stays taped to one corner. One icon sits slightly crooked, and the bin's eyes blink behind it.

## 2. A round
| Stage | What happens | Time | Sound |
|---|---|---|---|
| Draw | Draw your character, or Skip | 0–30 s | Quiet |
| Reveal | Still desktop, twitch, tear, pieces fly into place, zoom to the hero | 5 s | Silence, then paper rips |
| Calm | Try moving behind a closed gate | up to 10 s, skippable | Soft music |
| Warning | Shaking, the bin lid appears | 3 s | Rumble |
| Chase | Climb floors 1 to 5 | about 100 s | Loud |
| Collapse | Floor 6 crumbles behind you | about 15 s | Fast music |
| Escape | Freeze, blackout, last words, repair | about 12 s | Silence, then cute tune |

## 3. World and camera
- World: **1920×1080**. Keep the original screenshot for sharper drawing when zoomed.
- Character hitbox: **16×24 px**.

| View | Shows | When |
|---|---|---|
| Close (default) | 640×360 | Normal play |
| Overview | 1920×1080 | Reveal, or while holding zoom |

- Use 640×360. At 480×270 the next floor is off screen: the hero is only 175 px from the top, and floors are 180 px apart. Testing it would mean changing the hero position too.
- The hero sits about 65% down the view, so the next floor (180 px up) is visible.
- Hold **Tab** (or a gamepad trigger) to zoom out. Zoom takes 0.25 s. The bin keeps moving.
- In overview, an arrow marks the hero.
- The camera looks slightly ahead in the running direction and never leaves the world.
- Only 126 px are visible below the hero's feet, so with target gaps of 140–200 px the tide is usually off screen on floors 1–4. The bin must still be felt: its lid and eyes peek over the bottom edge, rising higher as the gap shrinks. The chomping gets louder too.

## 4. Screen to platforms
**Plan the route first, then tear the screen to fit it.**

1. Scale a copy evenly to fit inside 1920×1080. Fill any empty border with a darkened, blurred copy. Never stretch.
2. Detect rectangles with OpenCV (icons, windows, taskbar).
3. Plan the route with empty slots (see below).
4. Cut detected pieces and move them into slots. Crop, never stretch.
5. Too few pieces (for example one maximized window): slice large rectangles, then cut wallpaper chunks.
6. Draw a scribbled hole where each piece was.
7. Outline every solid piece and give it a paper edge, so it shows even on a black wallpaper. Anything without an outline is background.
8. Validate with the real movement code, with **all** solids placed.
9. If it fails, try 5 new seeds. Then use a hand-made route filled with their pieces.

Target: under 2 seconds. A debug key shows detection, route and hitboxes.

### Piece budget
A full route needs roughly **110 solid pieces** (about 14 per floor plus 25 stair steps). Most desktops won't have that many, so slicing is the normal case, not the backup.

| Detected thing | Used as | Why |
|---|---|---|
| Icons | Stair steps and short platforms | Most recognisable, seen up close |
| Title bars and taskbar | Long floor runs, cut into slots | Already platform shaped |
| Window bodies | Sliced into floor slots | Largest supply |
| Wallpaper | Last resort | Hardest to see |

- Floor platforms are 16 px thick. Art may hang below, but only the top 16 px is solid.
- Each detected icon appears at least once, near where the camera will pass.
- Where possible, build each floor mostly from one window, so you climb through your own apps. Mix pieces when a window is too small.

### The route
- 6 floors, 180 px apart. Floor 1 is at y = 1000, floor 6 at y = 100.
- Start bottom right. Floors 1, 3, 5 run left. Floors 2, 4, 6 run right.
- End top right at a big marker-drawn ✕.
- Each climb is 5 steps of 36 px.
- The floor above stays open over each staircase.
- Left, right and top edges are solid.
- Falling through a gap lands you on the floor below. It costs time, not a life.

| Floor | Teaches or tests | Gaps |
|---|---|---|
| 1 | Running and safe jumps | 2 small (32 px) |
| 2 | Longer jumps | 3, up to 48 px |
| 3 | Rhythm: short platforms in a row | 4, up to 48 px |
| 4 | **Restore Point**, then a breather | 2, up to 40 px |
| 5 | Hardest floor | 4, up to 64 px |
| 6 | Collapse: run, don't think | 3, up to 48 px |

### Route generator
- Slots are 64–192 px wide.
- A seed picks widths and gap positions within the table above. The same seed gives the same level.
- Check every pair of neighbouring slots by simulating jumps with the real movement code.
- Check headroom above every take-off point.
- Write the route tests before adding real screenshots.

## 5. Movement
| Value | Start with |
|---|---|
| Run speed | 120 px/s |
| Jump height | 48 px |
| Time to top | 0.35 s |
| Gravity | about 784 px/s² |
| Jump velocity | about 274 px/s |
| Coyote time | 0.10 s |
| Jump buffer | 0.10 s |
| Time to full run speed | 0.08 s |
| Maximum fall speed | 360 px/s |
| Corner nudge when a head clips an edge | up to 4 px |

- Releasing jump early makes a shorter jump.
- Flat gaps up to 67 px, steps up to 38 px. Check combined gaps with the jump formula.
- Use a fixed time step of 1/120 s. The player and the route validator call the same physics code.
- Squash on landing, paper dust when running, a small scared face when the bin is near.
- Controls: A/D or arrows, Space to jump, Tab to zoom, R to retry, Esc to pause or quit. Gamepad supported.

## 6. The Recycle Bin
A giant doodled bin with eyes and a flapping lid. Draw your own; don't copy the Windows icon.

- It rides on a **tide of crumpled paper** spanning the whole width. The top of the tide is the only thing that kills, except during the collapse.
- It sucks in pieces, chews, burps and gets angrier near the end.
- It spits some of your icons back into the air (decoration only).
- It starts 200 px below floor 1.

**Why it wants you:** your drawing is the one thing that ever got out of the bin, and it takes that personally.

### Chase speed
The **gap** is the height of the hero's feet above the tide.

`speed = 8.5 + 0.1 × (gap − target)`, kept between 3 and 16 px/s

| Floor | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Target gap (px) | 200 | 180 | 160 | 140 | 110 | 80 |

A rough simulation of floors 1 to 5 shows the gap shrinking floor by floor, for both quick and slow runners. Confirm this by playing.

### What the bin says
It talks: handwritten bubbles with chomping noises, no voice acting. One short line at a time, never covering the hero or the next jump.

| Stage | Example lines |
|---|---|
| Warning | “Delete…” |
| Chase | “Delete! DELETE!” / “I’m coming for you!” |
| Player close to the tide | “You can’t run away!” |
| Collapse | “NO! Get back here!” |

Don't repeat a line twice in a row. Leave a few seconds between lines.

### The collapse
- Reaching floor 6 starts it.
- A collapse front starts at the left end of floor 6, 1 s later, and travels right at 100 px/s.
- Only platforms **behind** the hero shake for 0.5 s and fall. The road ahead never changes.
- Dropping more than 90 px below floor 6 during the collapse is a death.
- Retry puts you at the start of floor 6 with the floor rebuilt and the bin 200 px below it.

### Bin states
| State | Starts when | Looks and sounds like |
|---|---|---|
| Sleeping | Calm | Lid only, quiet snore |
| Waking | Warning | Shake, eyes open |
| Hunting | Chase | Chewing pieces |
| Excited | Gap under 80 px | Lid flapping, drool of paper scraps |
| Furious | Collapse | Red accent, shouting |
| Beaten | ✕ touched | Frozen, then sulking |

### The ending
1. The player touches ✕. Everything **freezes** for 2.5 s, and the music cuts.
2. The screen fades to **black**.
3. One handwritten line. No deaths: “…how?” 1–4 deaths: “Next time, I will catch you.” 5 or more: “So close. So many times.”
4. Pieces float home and holes close, until it matches the original screenshot.
5. Your drawing climbs into a corner and gets taped there.
6. Show run time, best time, **Play again** (same screenshot, new route), **Same route** and **Quit**.

After the first escape, any key skips to the results.

### Chaos rules
- Flying icons, torn windows, paper and screen shake are **decoration** and never collide.
- Nothing covers the hero or the next jump.
- Cap moving pieces to hold 60 FPS.

## 7. Failing
- One touch of the tide is one death. No health bar.
- Where you come back:

| Died | Restart at | Bin |
|---|---|---|
| Before the Restore Point | Start of floor 1 | 200 px below |
| After it, before floor 6 | Restore Point | 200 px below |
| During the collapse | Start of floor 6 | 200 px below |

- Retry in under 2 seconds, same level and drawing. No Calm or Reveal again.
- A faint **ghost** replays your best run on the same route. It is saved as positions and a seed, never pixels.
- After 3 deaths, quietly slow the bin 10%.
- Show run time and best time. A run with a death still counts, with the clock running.

## 8. Art and character
- The screenshot stays real. Everything added looks drawn with a marker.
- Black, white and 2 accent colors: red for danger, blue for the Restore Point and ✕.
- One licensed handwritten font.
- Sprites wobble between 3 versions, about 8 times a second.
- Draw on a 48×48 canvas with a 16×24 hitbox guide. Tools: brush, eraser, undo, clear, 3 colors.
- **The drawing is a costume, not a power.** Everyone moves the same.
- Optional stick legs. Empty drawing gives the cursor mascot.
- A white edge keeps the hero visible. Test it at both zoom levels.

## 9. Privacy and capture
- Hide the game window, then capture one monitor.
- Preview: **Play / Blur / Choose another image**.
- The screenshot stays in memory. Never save or send it.
- For bug reports, save the seed and detected rectangles, no pixels.
- "Open an image" always works, and is the backup if capture fails.
- Make the app DPI aware before creating any window, or scaled displays give wrong sizes.
- Capture the monitor the game window is on, after a short wait (start with 200 ms) so the window is really gone.
- Saved files (settings, best times, ghosts) go in `%APPDATA%/Screenfall`.

## 10. Accessibility
- Turn off shaking and flashing, set volume, remap keys, slow the bin.
- Zoom can be set to toggle instead of hold.
- Never show danger by color or sound alone.

## 11. Do and don't
**Do**
- Spend one throwaway day testing detection on 10 desktops, including a black wallpaper, a maximized window and an ultrawide screen.
- Make movement fun on plain rectangles first.
- Test zoom early; it decides how the game feels.
- Keep tuning values in one config file.
- Test Windows scaling at 125% and 150%.
- Watch others play without helping.
- Keep a CREDITS file with licenses.

**Don't**
- Don't build capture or detection before the climb is fun.
- Don't add enemies, online play, an editor or full physics.
- Don't let chaos hide the route.
- Don't commit real screenshots.

## 12. Tech
Python 3.11 or newer, pygame-ce, OpenCV, NumPy, mss, pytest, PyInstaller, Git.

The folder layout and task list are in Part 3.

## 13. Build order
| Step | Build | Done when |
|---|---|---|
| 0 | Detection experiment (1 day) | You know what real desktops give you |
| 1 | Repo and window | Runs from a clean install |
| 2 | Movement, close camera, zoom | 2 minutes of jumping is fun |
| 3 | Grey-box climb, bin chase, collapse, checkpoint, ✕ | A friend asks to retry |
| 4 | Load image, detect, cut pieces | Looks right on 5 images |
| 5 | Route generator and validator | 20 varied images all finishable |
| 6 | Reveal, repair, bin art, sound | A round feels like a story |
| 7 | Live capture, preview, blur | Works on Windows |
| 8 | Drawing, ghost, menu, settings | No explanation needed |
| 9 | Windows build, GIF, video, README | Runs on a PC without Python. **Version 1 done** |

**Stop point:** if step 3 is not fun, fix it before going further.

**If time runs short,** cut in this order: ghost, gamepad, drawing tools (keep the mascot). Never cut the three wow moments.

## 14. Portfolio
- README opening with a GIF of the betrayal.
- A 30–60 s video: still desktop, tear, chase, collapse, repair.
- A Windows build, a "How I built it" page with debug pictures, and route tests.
- Use only sample screenshots in public.

## 15. After version 1
Only once version 1 is finished.
- **Two players:** shared screen, a hold-a-button bridge, and a bubble with 5 s to be rescued. Decide the camera then.
- **macOS and Linux:** check screen capture permissions and Wayland first.

## 16. Open questions
- Final name?
- What is the deadline, and who helps with art, sound and testing?

## Part 3: Project structure and tasks

### 1. Folder tree

```
screenfall/
├── README.md
├── SCREENFALL.md           # this file
├── CREDITS.md
├── LICENSE
├── .gitignore              # screenshots, saves, build output, venv
├── pyproject.toml          # package and pytest settings
├── requirements.txt        # pygame-ce, opencv-python-headless, numpy, mss
├── requirements-dev.txt    # pytest, pyinstaller
├── config/
│   └── tuning.toml         # every number from the design
├── src/screenfall/
│   ├── __init__.py
│   ├── __main__.py         # python -m screenfall
│   ├── app.py              # window, main loop, state switching
│   ├── config.py           # loads and checks tuning.toml
│   ├── core/
│   │   ├── clock.py        # fixed 1/120 s step
│   │   ├── input.py        # keyboard, gamepad, remapping
│   │   ├── events.py       # "landed", "died", "floor_reached"
│   │   └── rng.py          # seeded random numbers
│   ├── states/             # one file per screen or stage
│   │   ├── base.py
│   │   ├── menu.py
│   │   ├── preview.py      # Play / Blur / Choose another
│   │   ├── draw.py
│   │   ├── reveal.py
│   │   ├── play.py         # calm, warning, chase, collapse
│   │   ├── escape.py       # freeze, blackout, repair
│   │   ├── results.py
│   │   └── pause.py        # pause and settings
│   ├── world/              # game rules, no window needed
│   │   ├── level.py        # Piece, Slot and Level data
│   │   ├── physics.py      # the only movement code
│   │   ├── collision.py
│   │   ├── route.py        # floors, slots, gaps
│   │   ├── generator.py    # seed to route
│   │   ├── validator.py    # can it be finished?
│   │   ├── player.py
│   │   ├── tide.py         # chase speed and kill line
│   │   └── collapse_front.py
│   ├── vision/             # screenshot to pieces
│   │   ├── detect.py
│   │   ├── split.py        # large shapes into slots
│   │   ├── assign.py       # which piece goes in which slot
│   │   └── cut.py          # crop, outline, scribbled hole
│   ├── system/
│   │   ├── capture.py      # mss and "Open an image"
│   │   ├── dpi.py          # Windows scaling
│   │   ├── paths.py        # finds files, also in the built app
│   │   ├── report.py       # bug report: seed and rectangles
│   │   └── storage.py      # settings, best times, ghost
│   ├── render/
│   │   ├── camera.py       # close, overview, look-ahead
│   │   ├── renderer.py     # draw order
│   │   ├── sprites.py      # wobble, squash, stick legs
│   │   ├── bin_art.py      # bin states and peeking lid
│   │   ├── bubbles.py      # bin lines
│   │   ├── effects.py      # paper, shake, flying icons
│   │   ├── hud.py          # timer, arrow
│   │   └── debug.py        # detection, route, hitboxes
│   └── audio/
│       └── mixer.py        # music per stage, sound effects
├── assets/
│   ├── fonts/              # font and its license
│   ├── sprites/            # bin, mascot, X, Restore Point, paper
│   ├── sounds/sfx/
│   ├── sounds/music/
│   ├── text/bin_lines.json
│   └── fallback_routes/    # hand-made JSON routes
├── tools/
│   ├── detect_experiment.py  # step 0
│   ├── make_samples.py       # draws fake desktops
│   └── check_seeds.py        # validates 1,000 seeds
├── tests/
│   ├── test_physics.py
│   ├── test_tide.py
│   ├── test_generator.py
│   ├── test_validator.py
│   ├── test_detect.py
│   ├── test_privacy.py       # a round writes no pixels to disk
│   └── sample_images/        # fake desktops only
├── packaging/
│   ├── screenfall.spec
│   └── build.ps1
└── docs/
    ├── how_i_built_it.md
    └── media/                # GIF, video, debug pictures
```

### 2. Rules that keep it clean
- `world/` never opens a window, reads the screen or plays sound, so tests run fast.
- The player and validator share `physics.py`. Two copies would drift apart and break "Always fair".
- `vision/` takes an image and returns rectangles and pieces. It doesn't know about the player.
- Sound and effects react to events, so game rules never call them directly.
- `level.py` is the handover between parts: detection supplies pieces, the generator supplies slots, drawing reads the finished level.
- A piece holds its source rectangle and type. A slot holds position, size and floor. Neither needs a window to be tested.
- Screenshots stay in memory. Only `system/storage.py` writes player data.

### 3. Tasks by step

#### Step 0: Detection experiment
- [ ] `detect_experiment.py`: draw boxes on 10 desktops
- [ ] Count usable pieces on each and compare with the 110 needed
- [ ] Keep real screenshots outside the repo

#### Step 1: Repo and window
- [ ] Root files, `__main__.py`, `app.py`, `config.py`, `dpi.py`
- [ ] Clean install opens a window

#### Step 2: Movement and camera
- [ ] `clock.py`, `input.py`, `physics.py`, `collision.py`, `player.py`
- [ ] `camera.py`, `debug.py`, `test_physics.py`

#### Step 3: Grey-box game
- [ ] Hand-made route in `route.py`
- [ ] `level.py`, `tide.py`, `collapse_front.py`, `play.py`, `test_tide.py`
- [ ] Restore Point, ✕, instant retry
- [ ] Placeholder peeking lid
- [ ] A friend asks to retry

#### Step 4: Screenshot to pieces
- [ ] "Open an image" in `capture.py`
- [ ] `detect.py`, `split.py`, `cut.py`, `paths.py`
- [ ] `make_samples.py`, `test_detect.py`

#### Step 5: Generator and validator
- [ ] Tests first, then `generator.py`, `validator.py`, `assign.py`
- [ ] Fallback routes, `check_seeds.py`
- [ ] 20 varied images all finishable, each under 2 s

#### Step 6: Story
- [ ] Reveal and escape states, closed gate in the calm stage
- [ ] Bin art, bubbles, effects, mixer
- [ ] Polish the three wow moments

#### Step 7: Live capture
- [ ] Capture, preview, blur
- [ ] Test at 125% and 150% scaling, two monitors, ultrawide

#### Step 8: Player features
- [ ] Draw, menu, pause, results states
- [ ] Storage and ghost, gamepad, accessibility settings, `report.py`
- [ ] `test_privacy.py`

#### Step 9: Release
- [ ] Windows build, tested on a PC without Python
- [ ] GIF, video, README, "How I built it", CREDITS

### 4. Things you need to gather
- A licensed handwritten font.
- Sounds: paper rip, jump, land, chomp, burp, rumble, snore, tape.
- Music: calm, chase, collapse, ending tune.
- Art: bin in each state, lid, mascot, ✕, Restore Point, paper scraps.
- 10 test desktops and 3 or more playtesters.
