from pywinauto import mouse, keyboard
SH = [w for w in wins("Services") if w[2] == "MMCMainFrame"][0][0]
front(SH); time.sleep(0.5)
l, t, r, b = rect(SH)
mouse.click(coords=(l + 400, t + 162))
time.sleep(0.5)
keyboard.send_keys("MongoDB{SPACE}Server", with_spaces=True, pause=0.08)
time.sleep(1.5)
wshot("s01_services", SH)
