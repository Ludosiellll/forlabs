_act0 = act
def act(*steps):
    l, t, r, b = rect(CH)
    conv = []
    for s in steps:
        if s[0] in ("C", "DC", "RC", "M"):
            s = (s[0].lower(), s[1] + l, s[2] + t) + tuple(s[3:])
        conv.append(s)
    _act0(*conv)
act(("C", 100, 292, 4), ("s", "c04_dbs"))
