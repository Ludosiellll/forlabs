# сервер MongoDB, mongosh, pymongo, база component_shop_db в состоянии после ЛР 31
import zipfile
r = sh('powershell -c "Get-Service MongoDB -ErrorAction SilentlyContinue | fl Name,Status"')
if "Running" not in r.stdout:
    j = json.load(urllib.request.urlopen("https://downloads.mongodb.org/full.json", timeout=120))
    msi = None
    for v in j["versions"]:
        if not v.get("production_release"): continue
        for d in v["downloads"]:
            if d.get("target") == "windows" and d.get("arch") == "x86_64" and d.get("msi") and d.get("edition") in ("base", "targeted"):
                msi = (v["version"], d["msi"]); break
        if msi: break
    print("MSI", msi)
    p = pathlib.Path(os.environ["RUNNER_TEMP"]) / pathlib.Path(msi[1]).name
    urllib.request.urlretrieve(msi[1], p)
    sh(f'msiexec /i "{p}" /qn /l*v "{os.environ["RUNNER_TEMP"]}\\msi.log" SHOULD_INSTALL_COMPASS="0" ADDLOCAL="ServerService"', timeout=1200, quiet=True)
    sh('powershell -c "Start-Service MongoDB; Get-Service MongoDB | fl Name,Status"')
rel = json.load(urllib.request.urlopen("https://api.github.com/repos/mongodb-js/mongosh/releases/latest", timeout=60))
a = [x for x in rel["assets"] if x["name"].endswith("win32-x64.zip")][0]
z = pathlib.Path(os.environ["RUNNER_TEMP"]) / a["name"]; urllib.request.urlretrieve(a["browser_download_url"], z)
zipfile.ZipFile(z).extractall(r"C:\mongosh")
MS = str(next(pathlib.Path(r"C:\mongosh").rglob("mongosh.exe")))
os.environ["PATH"] = str(pathlib.Path(MS).parent) + ";" + os.environ["PATH"]

print("mongosh", MS)
sh("mongosh --version"); sh("mongod --version 2>nul || where mongod")
sh('powershell -c "Get-ChildItem \\"C:\\Program Files\\MongoDB\\Server\\" | select Name"')
sh("python -m pip install pymongo", quiet=True); sh("python -c \"import pymongo,sys;print(pymongo.version, sys.version)\"")
sh("dotnet --list-sdks")
pathlib.Path(r"C:\Labs").mkdir(exist_ok=True)
seed = r'''
db = db.getSiblingDB("component_shop_db"); db.dropDatabase();
db.components.insertMany([
 { name: "Процессор Core i5-12400F", manufacturer: "Intel", price: 245, warranty_months: 36 },
 { name: "Видеокарта GeForce RTX 3060", price: 684, in_stock: true },
 { name: "Оперативная память DDR4 16 ГБ", price: 95, in_stock: true },
 { name: "SSD-накопитель 512 ГБ", price: 105, in_stock: false },
 { name: "Материнская плата B550", manufacturer: "ASUS", price: 210, in_stock: true,
   ports: ["USB 3.2", "HDMI", "DisplayPort", "M.2"], specs: { socket: "AM4", form_factor: "ATX", ram_slots: 4 } },
 { name: "Блок питания 650 Вт", manufacturer: "Chieftec", price: 129, in_stock: true,
   connectors: ["24-pin ATX", "8-pin CPU", "PCIe 6+2", "SATA"], dimensions: { width_mm: 150, height_mm: 86, depth_mm: 140 } },
 { name: "Процессор Ryzen 5 5600", price: 260, in_stock: true, manufacturer: { name: "AMD", country: "США", website: "amd.com" } }
]);
const c = db.customers.insertOne({ fio: "Иванов Алексей Петрович", address: "г. Бобруйск, ул. Советская, 15", phone: "+375 29 123-45-67" });
db.sales.insertOne({ receipt_number: 1, sale_date: "2023-11-02", component: "Процессор Core i5-12400F", quantity: 1, customer_id: c.insertedId });
printjson(db.components.find({}, { _id: 0, name: 1, price: 1 }).toArray());
'''
pathlib.Path(r"C:\Labs\seed.js").write_text(seed, encoding="utf-8")
sh(r'mongosh --quiet --file C:\Labs\seed.js')
