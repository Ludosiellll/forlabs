put("Lab5Builder.cs", 5); big("Lab5"); time.sleep(1); keyboard.send_keys("^r"); time.sleep(12)
n0 = tail("Lab5", 10**7).count("Скриншоты сохранены"); menu(2, 388)
for i in range(18):
    time.sleep(2)
    if tail("Lab5", 10**7).count("Скриншоты сохранены") > n0: break
print(n0, i); time.sleep(1)
for f in pathlib.Path(r"C:\Labs\Lab5\Скриншоты").glob("*.png"): (D / ("s" + f.name)).write_bytes(f.read_bytes())
