create_coll(347, "customers")
insert_json('''{
  "fio": "Иванов Алексей Петрович",
  "address": "г. Бобруйск, ул. Советская, 15",
  "phone": "+375 29 123-45-67"
}''', "h03_customer_json", None)
act(("C", 947, 639, 3), ("M", 1400, 870), ("s", "h04_customer"))
CUS = MC.component_shop_db.customers.find_one()
print("CUS", CUS)
create_coll(347, "sales")
insert_shell('''{
  "receipt_number": 1,
  "sale_date": "2023-11-02",
  "component": "Процессор Core i5-12400F",
  "quantity": 1,
  "customer_id": ObjectId("%s")
}''' % str(CUS["_id"]), "h05_sale_insert")
act(("C", 947, 637, 3), ("M", 1400, 870), ("s", "h06_sale"))
print(list(MC.component_shop_db.sales.find()))
act(("C", 605, 163, 3), ("M", 1400, 870), ("s", "x_schema_tab2"))
act(("C", 838, 544, 6), ("M", 1400, 870), ("s", "h07_schema"))
