act(("C", 124, 375, 3), ("C", 1259, 272, 1.5))
insert_json('''{
  "name": "Процессор Ryzen 5 5600",
  "price": 260,
  "in_stock": true,
  "manufacturer": {
    "name": "AMD",
    "country": "США",
    "website": "amd.com"
  }
}''', "h01_embedded_insert", None)
act(("C", 947, 639, 3))
print(MC.component_shop_db.components.find_one({"name": "Процессор Ryzen 5 5600"}))
l, t, r, b = rect(CH)
mouse.scroll(coords=(l + 800, t + 600), wheel_dist=-30); time.sleep(1.5)
act(("M", 1400, 870), ("s", "h02_embedded"))
