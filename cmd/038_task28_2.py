act(("M", 530, 76), ("C", 602, 76, 1.5), ("C", 380, 76, 2), ("M", 1400, 850), ("s", "x_t"))
act(("C", 1012, 123, 7), ("C", 800, 300, 1))
run_cmds(["use component_shop_db", 'db.createCollection("components")',
          'db.components.insertOne({ "name": "Процессор Core i5-12400F", "manufacturer": "Intel", "price": 245, "warranty_months": 36 })',
          "show dbs"], "d04_mongosh_variant")
