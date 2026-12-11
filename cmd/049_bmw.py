BMW = '''{
  "brand": "BMW",
  "model": "X5",
  "price": 9500000,
  "available": true,
  "equipment": ["Comfort", "Luxury", "M-Sport"],
  "specs": {
    "engine_volume": 3.0,
    "hp": 340,
    "fuel_type": "Дизель"
  }
}'''
def insert_json(js, shot1, shot2):
    act(("C", 376, 272, 1.5), ("C", 380, 351, 2.5), ("C", 960, 373, 1.5), ("C", 700, 480, 0.8), ("k", "^a"), ("k", "{DELETE}"))
    paste(js); time.sleep(1)
    act(("M", 1400, 870), ("s", shot1))
G_ins = None
insert_json(BMW, "e07_json", None)
