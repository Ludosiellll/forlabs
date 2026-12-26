import zipfile
for n in (4, 5):
    root = pathlib.Path(rf"C:\Labs\Lab{n}")
    with zipfile.ZipFile(D / f"Lab{n}.zip", "w", zipfile.ZIP_DEFLATED, strict_timestamps=False) as z:
        for top in ("Assets", "Packages", "ProjectSettings"):
            for f in (root / top).rglob("*"):
                if f.is_file(): z.write(f, f"Lab{n}/" + f.relative_to(root).as_posix())
    print(n, (D / f"Lab{n}.zip").stat().st_size)
