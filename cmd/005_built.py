def ignore():
    for h, t, c, r in wins("Administrator Privileges"):
        front(h); time.sleep(0.5)
        def cb(b, _):
            if "Ignore" in win32gui.GetWindowText(b): win32gui.PostMessage(b, win32con.BM_CLICK, 0, 0)
        win32gui.EnumChildWindows(h, cb, None)
        return True
def waitlog(name, s, sec=300):
    t0 = time.time()
    while time.time() - t0 < sec:
        ignore(); time.sleep(3)
        t = tail(name, 10**7)
        if s in t: return True
    return False
print(waitlog("Lab4", "сцена собрана"))
time.sleep(5); print(wins()); big("Lab4"); time.sleep(4); screen("a")
import re
print("\n".join(l for l in tail("Lab4", 10**7).splitlines() if re.search(r"Exception|error CS|ЛР 4|Error", l))[:3000]); print(tail("Lab4", 1500))
