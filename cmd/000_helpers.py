import ctypes, subprocess, time, json, urllib.request, pathlib, os
from ctypes import wintypes
import win32api, win32con, win32gui
user32 = ctypes.windll.user32
def sh(cmd, timeout=900, quiet=False):
    r = subprocess.run(cmd, shell=True, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=timeout)
    if not quiet:
        print(r.stdout[-6000:], r.stderr[-3000:], "rc=", r.returncode)
    return r
def screen(name):
    img = ImageGrab.grab(); img.save(D / f"{name}.png"); return img
def rect(hwnd):
    r = wintypes.RECT()
    ctypes.windll.dwmapi.DwmGetWindowAttribute(hwnd, 9, ctypes.byref(r), ctypes.sizeof(r))
    return (r.left, r.top, r.right, r.bottom)
def front(hwnd):
    try:
        from pywinauto import Application
        Application(backend="win32").connect(handle=hwnd).window(handle=hwnd).set_focus()
    except Exception as e:
        print("front err", e)
        user32.SetForegroundWindow(hwnd)
def wshot(name, hwnd, pad=0, focus=True):
    if focus:
        front(hwnd); time.sleep(0.7)
    l, t, r, b = rect(hwnd)
    ImageGrab.grab(bbox=(l - pad, t - pad, r + pad, b + pad)).save(D / f"{name}.png")
def wins(pat=""):
    res = []
    def cb(h, _):
        if win32gui.IsWindowVisible(h):
            t = win32gui.GetWindowText(h)
            if pat.lower() in t.lower() and t:
                res.append((h, t, win32gui.GetClassName(h), rect(h)))
    win32gui.EnumWindows(cb, None)
    return res
G.update(dict(sh=sh, screen=screen, rect=rect, front=front, wshot=wshot, wins=wins))
modes = set(); i = 0
while True:
    try:
        m = win32api.EnumDisplaySettings(None, i)
    except Exception:
        break
    modes.add((m.PelsWidth, m.PelsHeight)); i += 1
print("modes", sorted(modes))
cur = win32api.EnumDisplaySettings(None, win32con.ENUM_CURRENT_SETTINGS)
print("current", cur.PelsWidth, cur.PelsHeight)
want = [m for m in [(1920, 1080), (1680, 1050), (1600, 900), (1440, 900), (1366, 768), (1280, 1024)] if m in modes]
if want:
    cur.PelsWidth, cur.PelsHeight = want[0]
    cur.Fields = win32con.DM_PELSWIDTH | win32con.DM_PELSHEIGHT
    print("change", want[0], win32api.ChangeDisplaySettings(cur, 0))
print(sh('powershell -c "(Get-CimInstance Win32_OperatingSystem) | fl Caption,OSArchitecture,Version,MUILanguages"', quiet=True).stdout)
print(wins())
