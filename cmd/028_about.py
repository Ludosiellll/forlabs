act(("s", "c10_helpmenu"))
act(("c", 490, 327, 2.5))
print(wins())
ab = [w for w in wins() if w[2] == "#32770" or "About" in w[1]]
print(ab)
act(("S", "c11_about_screen"))
if ab:
    wshot("c11_about", ab[0][0], focus=False)
