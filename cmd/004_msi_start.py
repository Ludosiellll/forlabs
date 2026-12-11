for h, t, c, r in wins("hosted-compute-agent"):
    win32gui.ShowWindow(h, win32con.SW_MINIMIZE)
time.sleep(1)
PROC = subprocess.Popen(["msiexec", "/i", str(MSI)])
from pywinauto import Desktop, Application
for i in range(60):
    ws = [w for w in wins("Setup") if "MongoDB" in w[1]]
    if ws:
        break
    time.sleep(2)
print(ws)
time.sleep(3)
H = ws[0][0]
wshot("i01_welcome", H)
APP = Application(backend="win32").connect(handle=H)
DLG = APP.window(handle=H)
for c in DLG.children():
    print(c.class_name(), repr(c.window_text()), c.rectangle(), c.is_enabled())
