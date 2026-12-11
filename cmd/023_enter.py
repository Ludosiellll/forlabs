import win32api
def enter():
    win32api.keybd_event(0x0D, 0x1C, 0, 0); time.sleep(0.05); win32api.keybd_event(0x0D, 0x1C, 2, 0); time.sleep(0.3)
print(win32gui.GetWindowText(win32gui.GetForegroundWindow()))
enter(); time.sleep(4)
act(("s", "c07c"))
