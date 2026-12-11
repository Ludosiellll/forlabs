subprocess.Popen("mmc services.msc", shell=True)
for i in range(30):
    ws = [w for w in wins("Services") if w[2] == "MMCMainFrame"]
    if ws: break
    time.sleep(1)
time.sleep(4)
SH = ws[0][0]
win32gui.MoveWindow(SH, 200, 100, 1400, 800, True)
time.sleep(1)
from pywinauto import Application as UApp
ua = UApp(backend="uia").connect(handle=SH)
sw = ua.window(handle=SH)
lst = sw.child_window(control_type="List", found_index=0)
it = lst.child_window(title_re="MongoDB Server.*", control_type="ListItem")
it.wrapper_object().ensure_visible() if hasattr(it.wrapper_object(), "ensure_visible") else None
it.click_input()
time.sleep(1)
wshot("s01_services", SH)
