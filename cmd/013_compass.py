win32gui.PostMessage(SH, win32con.WM_CLOSE, 0, 0)
EXE = r"C:\Users\runneradmin\AppData\Local\MongoDBCompass\app-1.53.4\MongoDBCompass.exe"
CP = subprocess.Popen([EXE, "--remote-debugging-port=9222"])
time.sleep(20)
print(wins())
from playwright.sync_api import sync_playwright
PW = sync_playwright().start()
BR = PW.chromium.connect_over_cdp("http://127.0.0.1:9222")
for c in BR.contexts:
    for p in c.pages:
        print("PAGE", p.url, p.title())
PG = [p for c in BR.contexts for p in c.pages][0]
print(PG.inner_text("body")[:2000])
CH = [w for w in wins("MongoDB Compass") if w[2] == "Chrome_WidgetWin_1"][0][0]
wshot("c01_start", CH)
