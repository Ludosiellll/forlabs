import shutil
U = r"C:\Unity\Editor\Unity.exe"
def tail(name, n=2500):
    p = rf"C:\Labs\{name}_ed.log"
    return open(p, encoding="utf-8", errors="replace").read()[-n:] if os.path.exists(p) else "no log"
def ed(name, *a):
    return subprocess.Popen([U, "-projectPath", rf"C:\Labs\{name}", "-force-d3d11", "-logFile", rf"C:\Labs\{name}_ed.log", *a])
def big(name):
    for h, t, c, r in wins(name):
        if "Unity" in t and c == "UnityContainerWndClass":
            win32gui.ShowWindow(h, win32con.SW_MAXIMIZE); front(h); return h
def imp(n):
    r = subprocess.run([U, "-batchmode", "-quit", "-projectPath", rf"C:\Labs\Lab{n}", "-importPackage", str(WS / "pkg" / f"lab{n}.unitypackage"), "-logFile", rf"C:\Labs\imp{n}.log"], timeout=1500)
    t = open(rf"C:\Labs\imp{n}.log", encoding="utf-8", errors="replace").read()
    import re
    return n, r.returncode, "\n".join(l for l in t.splitlines() if re.search(r"error CS|Exception|warning CS", l))[:2000], t[-500:]
import concurrent.futures as cf
with cf.ThreadPoolExecutor(2) as ex:
    for f in [ex.submit(imp, 4), ex.submit(imp, 5)]: print(*f.result(), sep="\n")
P = ed("Lab4", "-executeMethod", "Lab4Builder.Build")
for i in range(40):
    time.sleep(5)
    if "сцена собрана" in tail("Lab4", 10**7): break
print(wins()); big("Lab4"); time.sleep(3); screen("lab4_built"); print(tail("Lab4"))
