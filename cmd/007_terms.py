def click(x, y):
    win32api.SetCursorPos((x, y)); time.sleep(0.2)
    win32api.mouse_event(2, 0, 0); time.sleep(0.05); win32api.mouse_event(4, 0, 0)
def terms():
    for h, t, c, r in wins("Unity Editor Software Terms"):
        front(h); time.sleep(1); l, tp, rr, b = rect(h)
        click(l + 27, tp + 452); time.sleep(1); screen("terms_checked")
        click(l + 382, tp + 481); time.sleep(3)
        return True
def waitlog(name, s, sec=100):
    t0 = time.time()
    while time.time() - t0 < sec:
        ignore(); time.sleep(3)
        if s in tail(name, 10**7): return True
    return False
print("terms", terms(), wins())
print(waitlog("Lab4", "сцена собрана")); time.sleep(4)
print(wins()); big("Lab4"); time.sleep(4); screen("a")
import re
print("\n".join(l for l in tail("Lab4", 10**7).splitlines() if re.search(r"Exception|error CS|ЛР 4|Error", l))[:3000])
