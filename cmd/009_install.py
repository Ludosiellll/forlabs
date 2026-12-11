click("Next")
cur(); dump()
wshot("i06_ready", H)
click("Install")
time.sleep(8)
cur(); wshot("i07_progress", H)
for i in range(240):
    ok = [c for c in kids() if c.window_text().replace("&", "") == "Finish"]
    if ok:
        break
    time.sleep(3)
cur(); dump()
wshot("i08_finish", H)
print(wins())
