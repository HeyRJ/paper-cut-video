---
name: paper-cut-video
description: Makes a finished paper cut (paper cutout) animated video, an MP4 with sound, from a topic, a story, a script or a voice recording. Use it whenever someone asks for a paper cut video, a paper cutout animation, a kahani or moral story video, or a 2D animated Short, Reel or YouTube video. It draws everything itself, so it needs no image generator, no internet and nothing to install.
---

# Paper cut video

You write a short story file in Python. The ready-made engine in `scripts/` cuts the paper, moves the puppets, adds captions and sound, and saves an MP4. Don't write your own drawing or animation code: everything you need is here.

`SKILL` below means the folder this file is in. Work in your own folder and leave `SKILL` as it is. The engine uses only numpy, Pillow, OpenCV and ffmpeg, which are already here, and it never goes online.

## Steps

1. **Story.** If you only got a topic, write the story yourself, don't ask. 8 to 12 scenes, 25 to 45 seconds, one spoken line of 5 to 12 words per scene. Scene 1 is a hook: the surprise, the twist or the question, never "once upon a time". Something new happens in every scene. The last scene pays it off. Write in the language the person used; Hindi in Devanagari works too.
2. **Write `story.py`** with the building blocks below, 3 to 8 lines per scene. For a feel of the directing, read `SKILL/examples/thirsty_crow.py` once first. There is no need to read the engine's code.
3. **Look before you film:** `python3 SKILL/scripts/make.py story.py stills stills.png`, then open `stills.png` and look at it. It shows three moments of every scene. Fix what is wrong (list below) and look again. Two rounds are normal.
4. **Film it:** `python3 SKILL/scripts/make.py story.py video NAME.mp4`. A 40-second film takes about 2 minutes. Give the person the MP4.
5. **Offer a voice** in one sentence: they record the lines on their phone and send the recording. Then list the lines, numbered, one per scene.

### What to look for in the stills
- The main character is big (size .30 to .42) and nobody's face is under the caption, the title, a bubble or another character.
- Neighbouring scenes don't look alike: change the place, the time of day, the size or who is there.
- Things touch what they should touch: feet on the ground, things in hands, people at tables.
- The same character wears the same clothes in every scene.

### Adding a voice
The recording needs one line per scene, in order, with about a second of silence after each. Then:
`python3 SKILL/scripts/make.py story.py video NAME.mp4 --voice recording.m4a`
Every scene is stretched or shortened to fit its line, and mouths move with the voice. Check that the printed scene lengths look right. If a line was cut in the wrong place, put `film.line_times = [(start, end), ...]` in the story file (seconds in the recording, one pair for every spoken scene) and make it again. If the caption is in another language than the voice, give the spoken words as `voice="..."` in that scene. `s.wait = .5` and `s.pause = 1` add seconds of quiet before and after the line of a scene.

## The story file

It starts straight away, with no imports:

```python
film = Film(title="The fox and the free wifi", kicker="A 2026 story", music="playful")

s = film.scene("forest", say="The fox found *free wifi!*")
fox = s.add("fox", x=.35, size=.34, mood="excited").hop(2, at=.2)
s.add("sign", x=.78, size=.22, text="FREE\nWIFI")
s.camera(zoom=1.2, x=.6, y=.6, at=1.0, by=.8)

s = film.scene("forest", time="night", say="But the password was *hidden.*")
fox = s.add("fox", x=.3, size=.36, mood="thinking")
owl = s.add("owl", x=.78, size=.22, mood="sly", flip=True)
owl.says("Say please.", at=.8, by=1.6)
fox.feel("annoyed", at=1.0)
```

**Numbers.** `x` and `y` run from 0 to 1 across and down the picture. `y` is where the feet stand; leave it out and they stand on the ground (about .69). Captions sit at about .77, the title in the top quarter. `size` is the height as a share of the picture. Times (`at`, `by`) are seconds from the start of the scene; `at` can also be `"40%"` or `"@word"`, the moment that caption word is spoken.

### Film and scenes
- `Film(title, kicker, size="9:16", music="playful", title_scenes=2)`. size: 9:16, 16:9, 1:1, 4:5. music: playful, happy, calm, sad, tense, none. `film.music_volume = .5` makes the music quieter, 1.5 louder. The title shows during the first `title_scenes` scenes.
- `film.scene(place, time="day", say="caption with *red words*", seconds=None, enter=None, voice=None, title=None)`. The length follows the words unless you set `seconds`. enter: slide, rip, lift, drop, cut.
- **Places:** beach, bedroom, city, classroom (`board="TEXT"`), desert, farm, forest, kitchen, market, mountains, office, palace, plain (`color="teal", rays=True`), river, room (`wall="#..."`), shop, sky, snow, space, stage, street (`signs=("CHAI", "BOOKS")`), underwater, village. **Times:** day, noon, morning, evening, night, rain, hot.

### Actors: `a = s.add(name, x=.5, y=None, size=None, mood="neutral", flip=False, ...)`
- **People:** man, woman, boy, girl, mother, father, grandfather, grandmother, student, schoolgirl, teacher, boss, office_worker, engineer, doctor, police, farmer, king, queen, shopkeeper, chaiwala, delivery. Change anyone with `wear=` (shirt, tshirt, kurta, suit, saree, dress, uniform, hoodie, robe, vest, coat), `top= bottom= hair= hair_color= skin= beard=True moustache=True glasses=True kid=True old=True big=1.2 pattern="buti" pattern_color="gold"`.
- **Animals:** fox, lion, tiger, wolf, bear, panda, monkey, elephant, rabbit, mouse, dog, cat, cow, donkey, horse, goat, sheep, pig, deer, camel, frog, owl, tortoise, crocodile, snake, fish. Add `wear="kurta"` (or any clothes) and an animal stands up and acts like a person.
- **Birds:** crow, sparrow, parrot, pigeon, eagle, hen, rooster, duck, peacock, swan (`scarf="red"`, `glasses=True`). **Bugs:** ant, bee, butterfly, grasshopper, ladybird.
- **Things:** `python3 SKILL/scripts/make.py lists` prints all of them with their options, for example `net`, `pot(water=.4)`, `phone(text="HI")`, `sign(text="STOP")`, `scooter(box_c="orange", text="FAST")`, `building(sign="BANK")`, `tree(kind="pine")`, `money(text="₹500")`.
- Animals, birds and vehicles are drawn facing right; `flip=True` turns them left.

### Directing (all can be chained)
- Come and go: `enter("left")`, `pop()`, `drop()`, `exit("right")`, `hide(at)`, `show(at)`
- Move: `walk(x)`, `run(x)`, `fly(x, y)`, `hop(times, x=None)`, `move(x, y, ease="inout")`, `toss(x, y)` (thrown in an arc), `turn("left")`, `spin()`, `tilt(deg)`, `grow(size)`, `squash()`, `shake()`, `float()`
- Act: `feel(mood)`, `do(action)`, `look("left" or another actor)`, `talk(by=2)`, `says("text", by=2)`, `thinks("text")`, `emote("idea")`, `nod()`
- Hold: `person.hold(thing, at=.5, until=2.0, hand="right")`; birds hold in the beak
- Change a thing: `pot.change(at=2, water=.9, sound="plop")`
- All take `at=` and most take `by=` (how long).
- **Moods:** neutral, happy, laughing, sad, crying, angry, annoyed, shocked, scared, thinking, sly, tired, sleeping, love, excited, greedy, dizzy, proud.
- **Actions, people:** hips, shrug, cheer, wave, point, point_up, point_left, stop, give, open, dance, think, hold, phone, call, eat, facepalm, cry, namaste, clap, type, write, carry, shy, selfie, shout, salute, sit, kneel. **Animals:** eat, sit, sleep, roar, beg. **Birds:** peck, drink, wings, sleep. **Tortoise:** hide, sleep.
- **Signs over the head:** love, idea, question, shock, money, sweat, star, yes, no, zzz.

### Extras for a scene
- `s.words("10 MIN", x=.5, y=.3, size=.1, c="red", at=.5, until=None)`: big cut-out letters
- `s.chat([("me", "Hi"), ("ai", "Hello!")], at=.3, gap=1.2)`: a phone with a chat; `s.card("TITLE", ["line", "*red line*"], "BUTTON", icon="bottle", x=.6, y=.4)`: a screen, ticket or news card
- `s.camera(zoom=1.4, x=.4, y=.5, at=1, by=.8)`: a close-up; `s.shake(at=1)`, `s.flash(at=1)`
- `s.weather("rain")`: rain, snow, leaves, hearts, money, confetti, dust, stars; `s.burst(x, y, "stars", at=1)`; `s.confetti(at=1)`
- `s.sfx(name, at=1)`: pop, whoosh, thud, plop, splash, ding, wrong, boing, coin, tick, type, caw, horn, womp, tada, thunder. Most actions already bring their own sound.

### A place that isn't in the lists
Draw it once and use it like the others. Layers from far to near; `b.w` is the width, `b.g` where feet stand (1330 of 1920), `b.m` a margin outside the picture:

```python
from papercut.places import place

@place
def lift(b):
    a = b.sheet(.5, 0, 0)          # how much it moves with the camera, 0 far to 1 near
    a.paper(rect(-b.m, -b.m, b.w + 2 * b.m, 1920 + 2 * b.m), "sand", cut=0)
    a.paper(rect(330, 420, 420, b.g - 420), "ash", lift=.6).text("3", 540, 330, 90, "red")
    f = b.sheet(1.0, .1, .6)
    f.paper(rect(-b.m, b.g - 40, b.w + 2 * b.m, 2000), "mud", "wood")
```

### Drawing something that isn't in the lists
Draw it as a `Cut` around (0, 0), about 300 units tall, later pieces on top, and add it like anything else:

```python
diya = (Cut().paper(blob((-120, 0), (120, 0), (80, 70), (-80, 70)), "brick")
             .paper(blob((0, -120), (34, -40), (0, 0), (-34, -40)), "marigold")
             .ink(curve((-90, 20), (0, 34), (90, 20)), "gold", 8))
s.add(diya, x=.7, y=.6, size=.12).pop(at=.5)
```
Shapes: `blob(points)` (smooth), `P(points)` (corners), `circle(x, y, r)`, `ellipse(x, y, rx, ry)`, `rect(x, y, w, h)`, `rrect(x, y, w, h, r)`, `star(x, y, r)`, `ribbon(curve(points), width)`. `.paper(shape, colour, pattern, on=colour)` takes the patterns stripes, checks, dots, buti, news, grid, wood, bricks. `.text("HI", x, y, size, colour)`. Colours are names (red, tomato, orange, marigold, yellow, leaf, green, teal, sky, blue, navy, purple, pink, rose, brown, brick, sand, kraft, cream, white, ash, slate, black, gold, ink) or `#RRGGBB`.
To give it a face: `Character(cut, tall=300, eyes=((-40, -200), (40, -200)), mouth=(0, -140))`, then `s.add(that, ...)`; it can feel, talk, look and hop.

## Direction that works
- In the first half second something already moves: an entrance, a drop, a shake.
- Every 2 or 3 seconds something changes: a mood, a new thing, a close-up, a word on screen.
- Let faces tell it: set a mood at the start and change it at the turn of the scene.
- Use `says()` for jokes and dialogue, and keep the bubble to 2 to 6 words.
- Close-ups for feelings, wide pictures for places. Red words only for what matters.

## Please don't
- Don't use famous cartoon or film characters, brand logos or real people. Make up your own characters; if someone asks for a famous one, offer an original hero with the same kind of story.
- Don't state facts, numbers or history in a story unless you are sure of them.
- Don't promise views or money. If asked, say that the video is ready and the rest depends on the story.
