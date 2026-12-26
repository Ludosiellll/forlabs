def menu(n, x=449):
    click(x, 33); time.sleep(1.0)
    for _ in range(n): keyboard.send_keys("{DOWN}"); time.sleep(0.2)
    enter()
click(1284, 762); time.sleep(0.5); click(1016, 759); time.sleep(1.5)
h4 = big("Lab4"); time.sleep(1)
click(449, 33); time.sleep(1); screen("menu"); keyboard.send_keys("{ESC}{ESC}"); time.sleep(0.5)
menu(1)
print(waitlog("Lab4", "сцена собрана", 40)); time.sleep(3); screen("a"); print(errs("Lab4")); print(wins()[:3])
