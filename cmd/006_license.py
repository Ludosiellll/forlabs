from pywinauto import Application
def cur():
    global H, DLG
    for i in range(30):
        ws = [w for w in wins("Setup") if "MongoDB" in w[1]]
        if ws:
            H = ws[0][0]; DLG = Application(backend="win32").connect(handle=H).window(handle=H); return H
        time.sleep(1)
def kids():
    cur(); return [c for c in DLG.children() if c.is_visible()]
def dump():
    for c in kids():
        print(c.class_name(), repr(c.window_text()[:90]), c.rectangle(), c.is_enabled())
def click(text):
    b = [c for c in kids() if c.window_text().replace("&", "") == text]
    b[0].click_input(); time.sleep(2.5)
cur()
cb = [c for c in kids() if c.class_name() == "Button" and "accept" in c.window_text().lower()]
cb[0].click_input(); time.sleep(1)
wshot("i02_license", H)
click("Next")
dump()
wshot("i03_setup_type", H)
