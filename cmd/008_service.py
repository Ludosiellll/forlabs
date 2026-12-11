def cur():
    global H, DLG
    for i in range(40):
        ws = [w for w in wins("MongoDB") if win32gui.IsWindow(w[0]) and w[2] in ("MsiDialogCloseClass", "MsiDialogNoCloseClass", "#32770")]
        if ws:
            try:
                H = ws[0][0]; DLG = Application(backend="win32").connect(handle=H).window(handle=H); DLG.children(); return H
            except Exception:
                pass
        time.sleep(1)
def click(text):
    b = [c for c in kids() if c.window_text().replace("&", "").replace(">", "").strip() == text]
    b[0].click_input(); time.sleep(3)
print(wins("MongoDB"))
cur(); dump()
wshot("i04_service", H)
click("Next")
print(wins("MongoDB"))
cur(); dump()
wshot("i05_compass", H)
