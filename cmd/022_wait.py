time.sleep(10)
act(("s", "c07b"))
r = sh(r'powershell -c "Get-Content \"C:\Program Files\MongoDB\Server\9.0\log\mongod.log\" -Tail 15"', quiet=True); print(r.stdout[-5000:])
print(open(r"C:\Program Files\MongoDB\Server\9.0\bin\mongod.cfg").read())
