act(("C", 362, 514, 1), ("C", 362, 497, 1), ("M", 1400, 870), ("s", "e09_cars_expanded"))
def form_doc(fields, shot):
    act(("C", 376, 272, 1.5), ("C", 380, 351, 2.5), ("C", 920, 373, 1.5))
    for i, (k, v, ty) in enumerate(fields):
        y = 410 + 17 * i
        act(("M", 600, y), ("w", 0.5), ("C", 470, y, 1.2), ("t", k), ("k", "{TAB}"), ("t", v), ("w", 0.4))
        if ty:
            act(("C", 865, y + 17, 1.2), ("t", ty), ("w", 0.3))
            enter(); time.sleep(0.8)
    act(("M", 700, 620), ("w", 0.5), ("s", shot))
# go to component_shop_db.components
act(("C", 135, 348, 2.5), ("M", 1400, 870), ("s", "x_csdb"))
