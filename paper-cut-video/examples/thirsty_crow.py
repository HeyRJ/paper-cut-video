# The thirsty crow, but it's 2026. Twelve scenes, one spoken line each (Hinglish voice, English captions).
film = Film(title="The thirsty crow has AI now", kicker="Class 1 story, 2026 version", music="playful", title_scenes=1)
sky = dict(time="hot")

# 1. The hook: he crash-lands next to the pot, and a phone pops up
s = film.scene("desert", **sky, say="Remember the thirsty crow? *Now he has AI!*", voice="प्यासा कौवा याद है? अब उसके पास AI है!", seconds=3.2)
s.add("pot", x=.80, size=.21, water=.22)
crow = s.add("crow", x=.40, size=.31, mood="tired", scarf="red", y=.60)
crow.fly(y=s.ground, at=0, by=.45).squash(at=.45)
s.burst(.40, .69, "dust", at=.45, n=14, sound="thud")
crow.feel("excited", at="@now").hop(2, at="@now")
s.add("phone", x=.80, y=.40, size=.19, text="AI", screen="lemon", rot=8).pop(at="@now", sound="ding").float()

# 2. The problem
s = film.scene("desert", **sky, say="But the water was *right at the bottom.*", voice="मटके में पानी था... पर एकदम नीचे।", seconds=2.8, enter="cut")
s.add("pot", x=.60, size=.36, water=.14)
crow = s.add("crow", x=.22, y=.60, size=.32, mood="happy", scarf="red", z=.5)
crow.do("peck", at=.2).feel("sad", at="@right")
s.camera(zoom=1.0, at=0, by=0).camera(zoom=1.24, x=.60, y=.62, at=.3, by=1.6)
s.sfx("wrong", at="@bottom")

# 3. He asks the AI
s = film.scene("desert", **sky, say="So he asked the *AI:* how do I drink this?", voice="तो कौवे ने AI से पूछा: भाई, ये पानी पियूँ कैसे?", seconds=3.4)
s.add("pot", x=.82, size=.20, water=.22)
crow = s.add("crow", x=.37, size=.33, mood="thinking", scarf="red")
phone = s.add("phone", size=.15, text="AI", screen="lemon")
crow.hold(phone, dx=70, dy=40)
crow.says("Bhai, how do I drink this?", at="@how", by=2)
s.sfx("type", at=.4)

# 4. The answer
s = film.scene("plain", color="teal", rays=True, say="*Drop pebbles in.* The water will rise.", voice="AI बोला: कंकड़ डालो, पानी ऊपर आ जाएगा।", seconds=3.2)
s.chat([("me", "Bhai, how do I drink this?"), ("ai", "Drop pebbles in the pot. The water will rise.")], at=-.9, gap=1.2, y=.40, size=.50)
crow = s.add("crow", x=.20, y=.74, size=.20, mood="thinking", scarf="red", z=3).enter("left", at=.2, by=.4)
crow.nod(10, at="@pebbles", by=.5).feel("annoyed", at="@the")
s.add("bulb", x=.86, y=.60, size=.11, rot=8, z=4).pop(at="@drop", sound="ding").float()

# 5. Too much work
s = film.scene("desert", **sky, say="Pebbles? *Who'll do all that work!*", voice="कंकड़? इतनी मेहनत कौन करे!", seconds=2.5)
for i, (x, y, k) in enumerate(((.68, .70, .035), (.76, .705, .045), (.85, .70, .038), (.72, .675, .036), (.80, .672, .034))):
    s.add("pebble", x=x, y=y, size=k, z=.7 + i * .01, c=("grey", "slate", "ash")[i % 3])
crow = s.add("crow", x=.38, size=.33, mood="annoyed", scarf="red")
crow.talk(at=.1, by=.4).talk(at="@who'll", by=1.4).nod(-14, at="@who'll", by=.6)
s.words("NO WAY", x=.5, y=.24, size=.115, c="red", at="@who'll", sound="wrong")

# 6. The shortcut
s = film.scene("plain", color="marigold", rays=True, say="He just *ordered water.* 10-minute delivery!", voice="उसने पानी order कर दिया। दस minute में delivery!", seconds=3.3)
card = s.card("QUICK WATER", ["1 bottle", "*10 minutes"], "ORDER NOW", icon="bottle", x=.58, y=.37, size=.46)
card.pop(at=.02).squash(at="@ordered")
crow = s.add("crow", x=.24, y=.725, size=.19, mood="happy", glasses=True, scarf="red", z=2)
crow.enter("left", at=.3, by=.5).hop(1, at="@ordered", height=.03)
s.burst(.58, .52, "stars", at="@ordered", sound="coin")
s.add("clock", x=.84, y=.64, size=.13, h=12, m=10, z=5, rot=9).pop(at="@10-minute").shake(at="@10-minute", by=.8)

# 7. The twist
s = film.scene("street", say="But the delivery guy was *a tortoise.* The rabbit was asleep.", voice="पर delivery वाला निकला... कछुआ! खरगोश तो सो रहा था।", seconds=4.2,
               signs=("CHAI", "WATER", "KIRANA"))
bike = s.add("scooter", x=.28, y=.70, size=.25, c="teal", box_c="orange", text="10 MIN", z=.70)
slow = s.add("tortoise", x=.345, y=.618, size=.125, cap="orange", mood="neutral", z=.71, rot=-13)
for a in (bike, slow):
    a.move(x=a.X.v0 + .12, at=0, by=4.4, ease="linear").float(k=.002)
slow.feel("happy", at="@tortoise")
rabbit = s.add("rabbit", x=.87, y=.69, size=.15, mood="sleeping", gesture="sleep", flip=True, z=.6).pop(at="@rabbit")
rabbit.emote("zzz", at="@asleep", by=2)
s.camera(zoom=2.3, x=.17, y=.55, at=0, by=0).camera(zoom=1.55, x=.46, y=.60, at="@was", by=.35).camera(zoom=1.0, x=.5, y=.5, at="@rabbit", by=.6)
s.sfx("horn", at="@tortoise")

# 8. The wait
s = film.scene("desert", time="evening", say="10 minutes... 2 hours... *evening.*", voice="दस minute... दो घंटे... शाम हो गई।", seconds=3.6)
crow = s.add("crow", x=.40, size=.31, mood="annoyed", scarf="red")
s.add("pot", x=.82, size=.20, water=.22)
crow.feel("tired", at=1.2).feel("sleeping", at=2.5).do("sleep", at=2.5).emote("zzz", at=2.7, by=2)
s.words("10 MIN", y=.30, size=.115, c="teal", at=.1, until=1.15)
s.words("2 HOURS", y=.30, size=.115, c="purple", at=1.2, until=2.3)
s.words("EVENING", y=.30, size=.115, c="red", at=2.35)
for t in (.5, .9, 1.6, 2.0):
    s.sfx("tick", at=t)

# 9. The old way after all: three pebbles, and the water climbs
s = film.scene("desert", time="evening", say="So he picked up *one pebble.* Then another. Then another.", voice="हार के, कौवे ने एक कंकड़ उठाया। फिर दूसरा। फिर तीसरा।", seconds=4.6)
pot = s.add("pot", x=.70, size=.33, water=.22)
crow = s.add("crow", x=.26, size=.30, mood="tired", scarf="red", z=.5)
for i, at in enumerate((1.6, 2.8, 3.8)):
    p = s.add("pebble", x=.3, y=.7, size=.042, c=("grey", "slate", "ash")[i], z=.9)
    p.show(at=at - .5)
    crow.hold(p, at=at - .5, until=at, dx=120, dy=20)
    p.toss(.70, .52, at=at, by=.36, height=.08).hide(at=at + .36)
    pot.change(at=at + .38, water=(.42, .64, .84)[i], sound="plop")
    s.burst(.70, .52, "drops", at=at + .36, n=8)
crow.feel("shocked", at=2.1).feel("happy", at=3.3)

# 10. It works
s = film.scene("desert", time="evening", say="And the water *came up!*", voice="और पानी... ऊपर आ गया!", seconds=2.5, enter="cut")
s.add("pot", x=.62, size=.36, water=.95)
crow = s.add("crow", x=.24, y=.60, size=.32, mood="love", scarf="red", z=.5).do("drink", at=.15)
s.camera(zoom=1.22, x=.58, y=.58, at=0, by=0).camera(zoom=1.0, x=.5, y=.5, at=.2, by=1.4)
s.confetti(at=.8, by=3)

# 11. The moral
s = film.scene("plain", color="purple", rays=True, say="AI shows you the way. But you drop *the pebbles yourself.*", voice="Moral? AI रास्ता बता देगा। पर कंकड़ आपको ही डालने पड़ेंगे।", seconds=4.6)
s.words("MORAL", y=.20, size=.13, c="yellow", at=.02)
crow = s.add("crow", x=.42, y=.71, size=.33, mood="proud", scarf="red")
crow.feel("happy", at="@but").hop(1, at="@but", height=.03)
phone = s.add("phone", x=.80, y=.43, size=.19, text="AI", screen="lemon", rot=10).pop(at="@ai").hide(at="@but")
stone = s.add("pebble", size=.055, c="ash")
crow.hold(stone, at="@but", dx=120, dy=20)

# 12. The last laugh, and where to get the file
s = film.scene("desert", time="night", say="*Claude made* this whole video. Free file on our channel.", voice="और ये पूरी video Claude ने बनाई है। आप भी बनाओ, free file channel पर है।", seconds=4.8)
s.add("pot", x=.93, y=.70, size=.15, water=.95, z=.6)
crow = s.add("crow", x=.81, y=.67, size=.27, mood="annoyed", scarf="red", flip=True, z=.5)
bike = s.add("scooter", x=-.06, y=.70, size=.22, c="teal", box_c="orange", text="10 MIN", z=.70)
slow = s.add("tortoise", x=-.005, y=.627, size=.11, cap="orange", mood="happy", z=.71, rot=-13)
for a in (bike, slow):
    a.move(x=a.X.v0 + .26, at=0, by=1.4, ease="out")
s.sfx("horn", at=.5)
slow.says("Order delivered!", at=1.2, by=9, side="up")
crow.nod(-16, at=1.7, by=.7)
s.words("FREE FILE", y=.21, size=.115, c="yellow", at="@free", sound="ding")
