act(("M", 700, 500), ("C", 1314, 123, 4), ("s", "c05_refresh"))
print(sh(r'dir "C:\Program Files\MongoDB\Server\9.0\bin"', quiet=True).stdout)
print(sh(r'dir /s /b "%LOCALAPPDATA%\MongoDBCompass\app-1.53.4\resources\*.json" | findstr /i pref', quiet=True).stdout[:2000])
