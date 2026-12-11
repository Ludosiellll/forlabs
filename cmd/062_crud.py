def cls():
    paste("cls"); time.sleep(0.4); enter(); time.sleep(1.5)
run_cmds(['db.components.find({ "name": "SSD-накопитель 512 ГБ" })'], "k01_find_text")
cls()
run_cmds(['db.components.find({ "price": { $gt: 90, $lt: 120 } })'], "k02_find_gt_lt")
cls()
run_cmds(['db.components.updateOne({ "name": "SSD-накопитель 512 ГБ" }, { $set: { "price": 105 } })',
          'db.components.find({ "name": "SSD-накопитель 512 ГБ" })'], "k03_update")
cls()
run_cmds(['db.components.insertOne({ "name": "Тестовая запись", "price": 0 })',
          'db.components.deleteOne({ "name": "Тестовая запись" })',
          'db.components.countDocuments({ "name": "Тестовая запись" })'], "k04_delete")
cls()
run_cmds(['db.components.updateOne({ "name": "SSD-накопитель 512 ГБ" }, { "price": 100 })'], "x_noset")
cls()
print(list(MC.component_shop_db.components.find({}, {"name": 1, "price": 1})))
