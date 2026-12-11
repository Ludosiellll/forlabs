act(("C", 1259, 272, 2), ("M", 800, 600))
l, t, r, b = rect(CH)
mouse.scroll(coords=(l + 800, t + 600), wheel_dist=-20); time.sleep(1.5)
act(("s", "f08_list_bottom"))
sh("python -m pip install -q pymongo", quiet=True)
import pymongo
MC = pymongo.MongoClient("mongodb://localhost:27017")
for d in MC.component_shop_db.components.find():
    print(d)
def insert_shell(js, shot):
    act(("C", 376, 272, 1.5), ("C", 380, 351, 2.5), ("C", 879, 373, 1.5), ("C", 700, 480, 0.8), ("k", "^a"), ("k", "{DELETE}"))
    paste(js); time.sleep(1)
    act(("M", 1400, 870), ("s", shot))
def create_coll(db_y, name):
    act(("C", 118, db_y, 3), ("C", 1183, 123, 2.5), ("t", name), ("C", 909, 615, 4))
create_coll(459, "departments")
insert_json('''{
  "dept_name": "Отдел разработки ИТ",
  "room": "Кабинет 404"
}''', "g01_dept_json", None)
act(("C", 947, 639, 3), ("M", 1400, 870), ("s", "g02_dept"))
DEP = MC.demo_store_db.departments.find_one()
print("DEP", DEP)
