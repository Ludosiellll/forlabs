# ЛР 33: консольное приложение C# + MongoDB.Driver
PROG = 'using System;\nusing System.Text;\nusing MongoDB.Bson;\nusing MongoDB.Driver;\n\nclass Program\n{\n    static void Main(string[] args)\n    {\n        Console.OutputEncoding = Encoding.UTF8;\n\n        // 1. Подключение к локальному серверу MongoDB\n        var client =\n            new MongoClient("mongodb://localhost:27017");\n        var database =\n            client.GetDatabase("component_shop_db");\n        var collection = database\n            .GetCollection<BsonDocument>("components");\n        Console.WriteLine(\n            "Успешное подключение к MongoDB!\\n");\n\n        // --- ОПЕРАЦИЯ 1: ДОБАВЛЕНИЕ ДАННЫХ ---\n        var cooler = new BsonDocument\n        {\n            { "name", "Кулер DeepCool AK400" },\n            { "manufacturer", "DeepCool" },\n            { "price", 89 },\n            { "in_stock", true },\n            { "status", "new" }\n        };\n        collection.InsertOne(cooler);\n        Console.WriteLine(\n            "1. Добавлен документ: Кулер DeepCool AK400.");\n\n        // --- ОПЕРАЦИЯ 2: ПОИСК ДАННЫХ ---\n        Console.WriteLine(\n            "\\n2. Комплектующие с ценой больше 200 руб.:");\n        var filter =\n            Builders<BsonDocument>.Filter.Gt("price", 200);\n        var found = collection.Find(filter).ToList();\n        foreach (var doc in found)\n        {\n            Console.WriteLine(\n                $"- {doc["name"]}: {doc["price"]} руб.");\n        }\n\n        // --- ОПЕРАЦИЯ 3: УДАЛЕНИЕ ДАННЫХ ---\n        var deleteFilter = Builders<BsonDocument>\n            .Filter.Eq("status", "new");\n        var result = collection.DeleteMany(deleteFilter);\n        Console.WriteLine(\n            $"\\n3. Удалено документов со статусом \'new\': " +\n            $"{result.DeletedCount}");\n\n        Console.ReadKey();\n    }\n}\n'
sh(r'dotnet new console -n ComponentShopApp -o C:\Labs\ComponentShopApp --framework net10.0', timeout=600)
H = console("ComponentShopApp", r"C:\Labs\ComponentShopApp", cols=110, lines=40)
line("dotnet add package MongoDB.Driver", 60)
line("dotnet list package", 15)
wshot("b1_nuget", H)
pathlib.Path(r"C:\Labs\ComponentShopApp\Program.cs").write_text(PROG, encoding="utf-8-sig")
line("cls", 1)
line("dotnet run", 90)
wshot("b2_run", H)
enter(); time.sleep(2)
line("exit", 1)
sh(r'type C:\Labs\ComponentShopApp\ComponentShopApp.csproj')
