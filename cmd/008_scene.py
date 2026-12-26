def anyway():
    for h, t, c, r in wins("Unofficial Unity source"):
        front(h); time.sleep(0.5); l, tp, rr, b = rect(h); click(l + 517, tp + 230); time.sleep(2); return True
def errs(name):
    import re
    return "\n".join(l for l in tail(name, 10**7).splitlines() if re.search(r"Exception|error CS|ЛР \d|Скриншоты|^\S*Error", l))[:3000]
print("import", anyway(), waitlog("Lab4", "сцена собрана", 70)); time.sleep(3)
print(wins()); big("Lab4"); time.sleep(2); screen("a"); print(errs("Lab4"))
