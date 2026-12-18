# посимвольный ввод Unicode через SendInput (для mongosh, где вставка из буфера не доходит)
PUL = ctypes.POINTER(ctypes.c_ulong)
class KI(ctypes.Structure):
    _fields_ = [("wVk", ctypes.c_ushort), ("wScan", ctypes.c_ushort), ("dwFlags", ctypes.c_ulong), ("time", ctypes.c_ulong), ("dwExtraInfo", PUL)]
class MI(ctypes.Structure):
    _fields_ = [("dx", ctypes.c_long), ("dy", ctypes.c_long), ("mouseData", ctypes.c_ulong), ("dwFlags", ctypes.c_ulong), ("time", ctypes.c_ulong), ("dwExtraInfo", PUL)]
class _U(ctypes.Union):
    _fields_ = [("ki", KI), ("mi", MI)]
class INP(ctypes.Structure):
    _fields_ = [("type", ctypes.c_ulong), ("u", _U)]
def _key(ch, up):
    i = INP(); i.type = 1; i.u.ki = KI(0, ord(ch), 0x0004 | (0x0002 if up else 0), 0, None)
    user32.SendInput(1, ctypes.byref(i), ctypes.sizeof(i))
def typ(text, pause=0.012):
    for ch in text:
        _key(ch, False); _key(ch, True); time.sleep(pause)
def tline(text, wait=1.5):
    typ(text); time.sleep(0.3); enter(); time.sleep(wait)
print("typer ok")
