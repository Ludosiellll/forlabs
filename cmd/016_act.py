from pywinauto import mouse, keyboard
import win32clipboard
def paste(text):
    win32clipboard.OpenClipboard(); win32clipboard.EmptyClipboard()
    win32clipboard.SetClipboardText(text, win32clipboard.CF_UNICODETEXT); win32clipboard.CloseClipboard()
    keyboard.send_keys("^v"); time.sleep(0.5)
def act(*steps):
    for s in steps:
        k = s[0]
        if k == "c": mouse.click(coords=(s[1], s[2])); time.sleep(s[3] if len(s) > 3 else 1.2)
        elif k == "dc": mouse.double_click(coords=(s[1], s[2])); time.sleep(1.2)
        elif k == "rc": mouse.right_click(coords=(s[1], s[2])); time.sleep(1.2)
        elif k == "m": mouse.move(coords=(s[1], s[2])); time.sleep(1)
        elif k == "t": keyboard.send_keys(s[1], with_spaces=True, pause=0.03); time.sleep(0.5)
        elif k == "k": keyboard.send_keys(s[1]); time.sleep(0.8)
        elif k == "p": paste(s[1])
        elif k == "w": time.sleep(s[1])
        elif k == "s": wshot(s[1], CH, focus=False)
        elif k == "S": screen(s[1])
act(("c", 960, 665, 3), ("c", 150, 336, 3), ("s", "c02_newconn"))
