act(("C", 1314, 123, 3), ("C", 1183, 123, 2.5), ("C", 712, 340, 0.8), ("t", "demo_store_db"), ("C", 712, 423, 0.8), ("t", "products"), ("M", 900, 820), ("s", "d01_createdb"))
act(("C", 911, 656, 5), ("M", 1400, 850), ("s", "d02_created"))
act(("C", 380, 76, 2), ("C", 1314, 123, 3), ("M", 1400, 850), ("s", "d02b_dblist"))
act(("C", 1012, 123, 7), ("C", 800, 300, 1))
run_cmds(["show dbs", "use demo_store_db",
          'db.products.insertOne({ "name": "Тестовый товар", "status": "active" })',
          "show dbs"], "d03_mongosh_demo")
