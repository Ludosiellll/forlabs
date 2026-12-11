import contextlib, ctypes, io, os, pathlib, subprocess, sys, time, traceback
ctypes.windll.shcore.SetProcessDpiAwareness(2)
WS = pathlib.Path(os.environ["GITHUB_WORKSPACE"])
OUT = pathlib.Path(os.environ["RUNNER_TEMP"]) / "outrepo"

def git(*a, cwd=WS, check=False):
    r = subprocess.run(["git", *a], cwd=cwd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if check and r.returncode:
        print("git", a, r.stdout, r.stderr)
    return r

url = git("remote", "get-url", "origin").stdout.strip()
hdr = git("config", "--get", "http.https://github.com/.extraheader").stdout.strip()
OUT.mkdir(parents=True, exist_ok=True)
git("init", "-q", "-b", "subd-mongo-out", cwd=OUT)
git("config", "user.name", "github-actions[bot]", cwd=OUT)
git("config", "user.email", "41898282+github-actions[bot]@users.noreply.github.com", cwd=OUT)
git("remote", "add", "origin", url, cwd=OUT)
git("config", "http.https://github.com/.extraheader", hdr, cwd=OUT)

def push(msg):
    git("add", "-A", cwd=OUT)
    git("commit", "-q", "-m", msg, cwd=OUT)
    for i in range(4):
        r = git("push", "-f", "origin", "HEAD:subd-mongo-out", cwd=OUT)
        if r.returncode == 0:
            return
        time.sleep(3 * (i + 1))

from PIL import ImageGrab
G = {"__name__": "cmd", "OUT": OUT, "WS": WS, "git": git, "ImageGrab": ImageGrab}
D = OUT / "boot"
D.mkdir(exist_ok=True)
(D / "hello.txt").write_text(sys.version + "\n" + os.environ.get("ImageOS", "") + "\n")
try:
    ImageGrab.grab().save(D / "screen.png")
except Exception as e:
    (D / "screen_err.txt").write_text(repr(e))
push("boot")

done = set()
last = time.time()
while time.time() - last < 45 * 60:
    r = git("fetch", "-q", "origin", "subd-mongo-cmd")
    if r.returncode:
        time.sleep(5)
        continue
    names = [n for n in git("ls-tree", "--name-only", "FETCH_HEAD", "cmd/").stdout.split() if n.endswith(".py")]
    todo = sorted(n for n in names if n not in done)
    if not todo:
        time.sleep(4)
        continue
    for n in todo:
        done.add(n)
        last = time.time()
        stem = pathlib.Path(n).stem
        D = OUT / stem
        D.mkdir(exist_ok=True)
        G["D"] = D
        code = git("show", f"FETCH_HEAD:{n}").stdout
        buf = io.StringIO()
        t0 = time.time()
        with contextlib.redirect_stdout(buf), contextlib.redirect_stderr(buf):
            try:
                exec(compile(code, n, "exec"), G)
            except SystemExit:
                pass
            except BaseException:
                traceback.print_exc()
        buf.write(f"\n[{time.time()-t0:.1f}s]\n")
        (D / "log.txt").write_text(buf.getvalue(), encoding="utf-8")
        try:
            ImageGrab.grab().save(D / "zz_screen.png")
        except Exception as e:
            (D / "zz_err.txt").write_text(repr(e))
        push(stem)
        if G.get("STOP"):
            sys.exit(0)
