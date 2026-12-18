# ЛР 32: замер без индекса, создание индекса, замер с индексом
winreg.SetValueEx(winreg.CreateKey(winreg.HKEY_CURRENT_USER, r"Console"), "FontSize", 0, winreg.REG_DWORD, 0x00100000)
sh("taskkill /f /im mongosh.exe", quiet=True)
for h, t, c, r in wins():
    if c == "ConsoleWindowClass": win32gui.PostMessage(h, win32con.WM_CLOSE, 0, 0)
time.sleep(2)
gen = r'''
db = db.getSiblingDB("component_shop_db");
const batch = [];
for (let i = 1; i <= 100000; i++) {
  batch.push({ name: "Тестовый компонент " + i, price: 10 + (i % 990), in_stock: i % 3 > 0 });
  if (batch.length === 10000) { db.components.insertMany(batch); batch.length = 0; }
}
print(db.components.countDocuments());
'''
pathlib.Path(r"C:\Labs\gen32.js").write_text(gen, encoding="utf-8")
sh(r'mongosh --quiet --file C:\Labs\gen32.js', timeout=600)
H = console("mongosh", r"C:\Labs", cols=110, lines=50)
line("mongosh --quiet", 6)
tline("use component_shop_db", 2)
tline("db.components.countDocuments()", 2)
tline("db.components.getIndexes()", 2)
wshot("a1_count_indexes", H)
tline("cls", 1); 
tline('db.components.find({ "name": "SSD-накопитель 512 ГБ" }).explain("executionStats").executionStats', 4)
wshot("a2_collscan", H)
tline("cls", 1)
tline('db.components.createIndex({ "name": 1 })', 4)
tline("db.components.getIndexes()", 2)
wshot("a3_create_index", H)
tline("cls", 1)
tline('db.components.find({ "name": "SSD-накопитель 512 ГБ" }).explain("executionStats").executionStats', 4)
wshot("a4_ixscan", H)
tline("cls", 1)
tline('db.components.find({ "name": "SSD-накопитель 512 ГБ" }).explain("executionStats").queryPlanner.winningPlan', 3)
wshot("a5_winningplan", H)
# тестовые документы больше не нужны, индекс остаётся
pathlib.Path(r"C:\Labs\del32.js").write_text('db = db.getSiblingDB("component_shop_db"); printjson(db.components.deleteMany({ name: /^Тестовый компонент/ })); print(db.components.countDocuments()); printjson(db.components.getIndexes());', encoding="utf-8")
sh(r'mongosh --quiet --file C:\Labs\del32.js')
tline("exit", 1); line("exit", 1)
