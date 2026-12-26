def put(name, n):
    pathlib.Path(rf"C:\Labs\Lab{n}\Assets\Editor\{name}").write_text(git("show", f"FETCH_HEAD:files/{name}").stdout, encoding="utf-8")
put("Lab4Builder.cs", 4); big("Lab4"); keyboard.send_keys("^r"); time.sleep(18)
n0 = tail("Lab4", 10**7).count("сцена собрана"); menu(1); time.sleep(9)
print(n0, tail("Lab4", 10**7).count("сцена собрана")); screen("a"); print(errs("Lab4"))
