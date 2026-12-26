put("Lab5Builder.cs", 5); big("Lab5"); time.sleep(1); keyboard.send_keys("^r"); time.sleep(12)
n0 = tail("Lab5", 10**7).count("Скриншоты сохранены"); menu(2, 388)
for i in range(18):
    time.sleep(2)
    if tail("Lab5", 10**7).count("Скриншоты сохранены") > n0: break
print(n0, i); time.sleep(1)
for f in pathlib.Path(r"C:\Labs\Lab5\Скриншоты").glob("*.png"): (D / ("s" + f.name)).write_bytes(f.read_bytes())
import zipfile
for n in (4, 5):
    root = pathlib.Path(rf"C:\Labs\Lab{n}")
    with zipfile.ZipFile(D / f"Lab{n}.zip", "w", zipfile.ZIP_DEFLATED) as z:
        for top in ("Assets", "Packages", "ProjectSettings"):
            for f in (root / top).rglob("*"):
                if f.is_file(): z.write(f, f"Lab{n}/" + f.relative_to(root).as_posix())
    print(n, (D / f"Lab{n}.zip").stat().st_size)
