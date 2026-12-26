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
from pywinauto import keyboard
import win32clipboard, winreg
def paste(text):
    win32clipboard.OpenClipboard(); win32clipboard.EmptyClipboard()
    win32clipboard.SetClipboardText(text, win32clipboard.CF_UNICODETEXT); win32clipboard.CloseClipboard()
    keyboard.send_keys("^v"); time.sleep(0.6)
def enter():
    win32api.keybd_event(0x0D, 0x1C, 0, 0); time.sleep(0.05); win32api.keybd_event(0x0D, 0x1C, 2, 0); time.sleep(0.3)
def line(text, wait=1.5):
    paste(text); enter(); time.sleep(wait)
# консоль: conhost, шрифт Consolas 18
k = winreg.CreateKey(winreg.HKEY_CURRENT_USER, r"Console")
winreg.SetValueEx(k, "FaceName", 0, winreg.REG_SZ, "Consolas")
winreg.SetValueEx(k, "FontSize", 0, winreg.REG_DWORD, 0x00100000)
winreg.SetValueEx(k, "FontFamily", 0, winreg.REG_DWORD, 0x36)
winreg.SetValueEx(k, "FontWeight", 0, winreg.REG_DWORD, 400)
k2 = winreg.CreateKey(winreg.HKEY_CURRENT_USER, r"Console\%%Startup")
for n in ("DelegationConsole", "DelegationTerminal"):
    winreg.SetValueEx(k2, n, 0, winreg.REG_SZ, "{B23D10C0-E52E-411E-9D5B-C09FDF709C7D}")
os.environ["DOTNET_NOLOGO"] = "1"; os.environ["DOTNET_CLI_TELEMETRY_OPTOUT"] = "1"
def console(title, cwd, cols=110, lines=48):
    subprocess.Popen(f'cmd /k "chcp 65001 >nul & mode con: cols={cols} lines={lines} & title {title} & cls"',
                     cwd=cwd, creationflags=subprocess.CREATE_NEW_CONSOLE)
    for i in range(30):
        time.sleep(1)
        w = [x for x in wins(title)]
        if w:
            h = w[0][0]; front(h); time.sleep(1); return h
    print("no window", title, wins()); return None
