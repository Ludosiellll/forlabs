front(ab[0][0]); time.sleep(0.5); enter(); time.sleep(1)
os.startfile("ms-settings:about")
time.sleep(8)
print(wins())
sw = [w for w in wins("Settings") if w[2] == "ApplicationFrameWindow"]
if sw:
    win32gui.MoveWindow(sw[0][0], 300, 80, 1200, 850, True); time.sleep(2)
    wshot("c12_about_windows", sw[0][0])
else:
    act(("S", "c12_screen"))
