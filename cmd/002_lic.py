import re
f = os.path.expandvars(r"%LOCALAPPDATA%\Unity\Unity.Licensing.Client.log")
print(os.path.exists(f), os.path.exists(r"C:\ProgramData\Unity\Unity_lic.ulf"))
if os.path.exists(f):
    seen = set()
    for l in open(f, encoding="utf-8", errors="replace"):
        # только строки об ошибках; почта, числа, идентификаторы и значения в кавычках скрыты
        if not re.search(r"(?i)error|fail|denied|unauthor|statuscode", l): continue
        l = re.sub(r"\S+@\S+", "<mail>", l)
        l = re.sub(r"(?i)(password|token|serial|user\w*|name|org\w*)(\W+)\S+", r"\1\2<hid>", l)
        l = re.sub(r"\b[0-9a-fA-F-]{8,}\b|\d{4,}|\"[^\"]*\"", "<id>", l)[:220]
        if l not in seen:
            seen.add(l); print(l.rstrip())
        if len(seen) > 40: break
