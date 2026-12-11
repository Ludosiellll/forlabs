click("Finish")
for h, t, c, r in wins("MongoDB Compass"):
    if c == "Chrome_WidgetWin_1":
        wshot("c00_autostart", h)
        win32gui.PostMessage(h, win32con.WM_CLOSE, 0, 0)
time.sleep(5)
print(wins())
print(sh('powershell -c "Get-ChildItem -Recurse -Filter MongoDBCompass.exe -ErrorAction SilentlyContinue -Path $env:LOCALAPPDATA,\'C:\\Program Files\',\'C:\\Program Files (x86)\' | select -Expand FullName"', quiet=True).stdout)
print(sh('powershell -c "Get-ChildItem -Recurse -Filter *Compass*.lnk -Path $env:APPDATA\\Microsoft\\Windows\\\'Start Menu\',\'C:\\ProgramData\\Microsoft\\Windows\\Start Menu\',$env:USERPROFILE\\Desktop,C:\\Users\\Public\\Desktop -ErrorAction SilentlyContinue | select -Expand FullName"', quiet=True).stdout)
print(sh('sc query MongoDB', quiet=True).stdout)
