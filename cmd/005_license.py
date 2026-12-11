def dump():
    for c in DLG.children():
        if c.is_visible():
            print(c.class_name(), repr(c.window_text()[:90]), c.rectangle(), c.is_enabled())
def click(text):
    b = [c for c in DLG.children() if c.is_visible() and c.window_text().replace("&", "") == text]
    b[0].click_input(); time.sleep(2)
click("Next")
dump()
wshot("i02_license_before", H)
cb = [c for c in DLG.children() if c.class_name() == "Button" and "accept" in c.window_text().lower()]
cb[0].click_input(); time.sleep(1)
wshot("i02_license", H)
