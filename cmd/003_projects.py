import glob, concurrent.futures as cf
U = r"C:\Unity\Editor\Unity.exe"
T = glob.glob(r"C:\Unity\Editor\Data\Resources\PackageManager\ProjectTemplates\*.tgz")
print("\n".join(T))
def tpl(s): return [t for t in T if s in os.path.basename(t)][0]
def mk(name, t):
    log = rf"C:\Labs\{name}.log"
    r = subprocess.run([U, "-batchmode", "-quit", "-createProject", rf"C:\Labs\{name}", "-cloneFromTemplate", t, "-logFile", log], timeout=1500)
    return name, r.returncode, open(log, encoding="utf-8", errors="replace").read()[-1500:]
os.makedirs(r"C:\Labs", exist_ok=True)
with cf.ThreadPoolExecutor(2) as ex:
    fs = [ex.submit(mk, "Lab4", tpl("template.2d")), ex.submit(mk, "Lab5", tpl("urp-blank"))]
    for f in fs: print(*f.result(), sep="\n")
sh(r"dir C:\Labs\Lab4 C:\Labs\Lab5 /b")
