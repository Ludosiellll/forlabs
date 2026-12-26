b = subprocess.run(["git", "show", "FETCH_HEAD:files/lab4.unitypackage"], cwd=WS, capture_output=True).stdout
pathlib.Path(r"C:\Labs\p4.unitypackage").write_bytes(b); print(len(b))
print(mk("LabC", tpl("template.2d"))[:2])
r = subprocess.run([U, "-batchmode", "-quit", "-projectPath", r"C:\Labs\LabC", "-importPackage", r"C:\Labs\p4.unitypackage", "-logFile", r"C:\Labs\impc.log"], timeout=600); print(r.returncode)
ed("LabC", "-executeMethod", "Lab4Builder.Build")
for i in range(80):
    time.sleep(3); ignore()
    if anyway(): print("anyway", i)
    if "сцена собрана" in tail("LabC", 10**7): break
time.sleep(4); print(i, "сцена собрана" in tail("LabC", 10**7)); screen("a"); print(errs("LabC"))
