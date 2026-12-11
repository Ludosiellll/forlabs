def run_cmds(cmds, shot, wait=2.5):
    for c in cmds:
        paste(c); time.sleep(0.4); enter(); time.sleep(wait)
    act(("M", 1400, 850), ("s", shot))
act(("C", 1273, 123, 6), ("C", 800, 300, 1))
run_cmds(["show dbs", "use demo_store_db",
          'db.products.insertOne({ "name": "Тестовый товар", "status": "active" })',
          "show dbs"], "d03_mongosh_demo")
