j = json.load(urllib.request.urlopen("https://downloads.mongodb.org/full.json", timeout=120))
best = None
for v in j["versions"]:
    if not v.get("production_release"):
        continue
    for d in v["downloads"]:
        if d.get("target") == "windows" and d.get("arch") == "x86_64" and d.get("msi"):
            print(v["version"], d.get("edition"), d["msi"])
            if best is None:
                best = (v["version"], d["msi"])
    if best and len([1 for _ in [0]]) and v["version"] != best[0]:
        break
print("BEST", best)
p = pathlib.Path(os.environ["USERPROFILE"]) / "Downloads" / pathlib.Path(best[1]).name
p.parent.mkdir(exist_ok=True)
urllib.request.urlretrieve(best[1], p)
G["MSI"] = p
print(p, p.stat().st_size)
