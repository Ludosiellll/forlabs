P5 = ed("Lab5", "-executeMethod", "Lab5Builder.Build")
ok = waitlog("Lab5", "сцена собрана", 75); print(ok); time.sleep(3); print([w[:2] for w in wins()]); screen("a"); print(errs("Lab5"))
