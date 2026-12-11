create_coll(459, "staff")
oid = str(DEP["_id"])
insert_shell('''{
  "fio": "Петров Алексей Сергеевич",
  "position": "Программист MySQL",
  "salary": 95000,
  "department_id": ObjectId("%s")
}''' % oid, "g03_staff_insert")
act(("C", 947, 637, 3), ("M", 1400, 870), ("s", "g04_staff"))
print(list(MC.demo_store_db.staff.find()))
act(("C", 605, 163, 3), ("M", 1400, 870), ("s", "x_schema_tab"))
