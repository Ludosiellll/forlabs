put("Lab5Builder.cs", 5); put("Lab4Builder.cs", 4); big("Lab5"); keyboard.send_keys("^r"); time.sleep(12)
menu(2, 388)
print(waitlog("Lab5", "Скриншоты сохранены", 50)); time.sleep(1); print(errs("Lab5"))
for f in pathlib.Path(r"C:\Labs\Lab5\Скриншоты").glob("*.png"): (D / ("s" + f.name)).write_bytes(f.read_bytes())
big("Lab5"); click(925, 61); time.sleep(5); click(915, 560); time.sleep(0.3); screen("k0")
def hold(vk, sec):
    win32api.keybd_event(vk, win32api.MapVirtualKey(vk, 0), 1, 0); time.sleep(sec); win32api.keybd_event(vk, win32api.MapVirtualKey(vk, 0), 3, 0)
hold(0x27, 1.0); screen("k1"); hold(0x26, 1.3); screen("k2"); click(925, 61); print(errs("Lab5")[-300:])
