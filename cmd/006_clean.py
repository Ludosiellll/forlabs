import re
def scrub(t):
    t = re.sub(r"(?i)(\bId|Machine Id|Session Id|Correlation Id)(:\s+)\S+", r"\1\2<hid>", t)
    return re.sub(r"\b[A-Z0-9]{2}(-[A-Z0-9]{4}){5}\b", "<hid>", t)
_tail = tail
def tail(name, n=2500): return scrub(_tail(name, n))
for f in OUT.rglob("log.txt"):
    f.write_text(scrub(f.read_text(encoding="utf-8")), encoding="utf-8")
# история ветки начинается заново, без старых логов
git("checkout", "-q", "--orphan", "tmpo", cwd=OUT); git("branch", "-D", "unity-out", cwd=OUT)
git("branch", "-m", "unity-out", cwd=OUT); print("ok")
