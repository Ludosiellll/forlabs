os.startfile(r"C:\Users\runneradmin\Desktop\MongoDB Compass.lnk")
for i in range(40):
    cw = [w for w in wins("MongoDB Compass") if w[2] == "Chrome_WidgetWin_1"]
    if cw: break
    time.sleep(1)
time.sleep(12)
CH = cw[0][0]
win32gui.ShowWindow(CH, win32con.SW_MAXIMIZE); time.sleep(3)
wshot("c01_start", CH)
from pywinauto import Application as UApp
CU = UApp(backend="uia").connect(handle=CH).window(handle=CH)
def tree(maxn=400):
    n = 0
    for e in CU.descendants():
        try:
            nm = e.window_text(); ct = e.element_info.control_type
        except Exception:
            continue
        if nm or ct in ("Button", "Edit", "Document", "TreeItem", "ListItem", "Tab", "TabItem", "CheckBox", "ComboBox"):
            print(ct, repr(nm[:80]), e.rectangle())
            n += 1
            if n > maxn: break
tree()
