act(("C", 947, 635, 3))
J1 = '''{
  "name": "Материнская плата B550",
  "manufacturer": "ASUS",
  "price": 210,
  "in_stock": true,
  "ports": ["USB 3.2", "HDMI", "DisplayPort", "M.2"],
  "specs": {
    "socket": "AM4",
    "form_factor": "ATX",
    "ram_slots": 4
  }
}'''
J2 = '''{
  "name": "Блок питания 650 Вт",
  "manufacturer": "Chieftec",
  "price": 129,
  "in_stock": true,
  "connectors": ["24-pin ATX", "8-pin CPU", "PCIe 6+2", "SATA"],
  "dimensions": {
    "width_mm": 150,
    "height_mm": 86,
    "depth_mm": 140
  }
}'''
insert_json(J1, "f04_json1", None)
act(("C", 947, 639, 3))
insert_json(J2, "f05_json2", None)
act(("C", 947, 639, 3), ("M", 1400, 870), ("s", "f06_list"))
act(("C", 1341, 272, 2.5), ("M", 1400, 870), ("s", "f07_table"))
