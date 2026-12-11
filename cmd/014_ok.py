e = [w for w in wins("Error") if w[2] == "#32770"]
if e:
    front(e[0][0]); time.sleep(0.5)
    from pywinauto import keyboard
    keyboard.send_keys("{ENTER}")
time.sleep(15)
print(wins())
print(CP.poll())
import urllib.request
try:
    print(urllib.request.urlopen("http://127.0.0.1:9222/json/version", timeout=5).read()[:500])
except Exception as ex:
    print("cdp", ex)
