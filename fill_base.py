from database import DatabaseManager

def fill_database():
    db = DatabaseManager()

    products = [
        # 📱 Смартфоны (10 шт.)
        ("Смартфон", "Apple iPhone 17 Pro Max", 750000, 15, "512GB, Цвет: Titanium Black"),
        ("Смартфон", "Apple iPhone 17", 520000, 25, "256GB, Цвет: Pacific Blue"),
        ("Смартфон", "Samsung Galaxy S26 Ultra", 720000, 12, "512GB, Цвет: Titanium Gray"),
        ("Смартфон", "Samsung Galaxy Z Fold 7", 950000, 5, "1TB, Цвет: Phantom Black"),
        ("Смартфон", "Samsung Galaxy A56", 250000, 30, "128GB, Цвет: Awesome Violet"),
        ("Смартфон", "Google Pixel 10 Pro", 600000, 8, "256GB, Цвет: Obsidian"),
        ("Смартфон", "Xiaomi 16 Pro", 550000, 20, "512GB, Цвет: Ceramic White"),
        ("Смартфон", "OnePlus 14", 480000, 10, "256GB, Цвет: Emerald Green"),
        ("Смартфон", "Nothing Phone (3)", 350000, 15, "256GB, Цвет: Transparent Dark"),
        ("Смартфон", "Huawei P70 Pro", 580000, 7, "512GB, Цвет: Rococo Pearl"),

        # 💻 Ноутбуки (10 шт. - теперь с SSD!)
        ("Ноутбук", "Apple MacBook Pro 16", 1800000, 4, "Проц: M5 Max, ОЗУ: 64GB, SSD: 2TB"),
        ("Ноутбук", "Apple MacBook Air 15", 750000, 10, "Проц: M4, ОЗУ: 16GB, SSD: 512GB"),
        ("Ноутбук", "ASUS ROG Zephyrus G16", 1200000, 6, "Проц: Core Ultra 9, ОЗУ: 32GB, SSD: 1TB"),
        ("Ноутбук", "Lenovo Legion Pro 7i", 1100000, 7, "Проц: i9-14900HX, ОЗУ: 32GB, SSD: 2TB"),
        ("Ноутбук", "Dell XPS 16", 1300000, 5, "Проц: Core Ultra 7, ОЗУ: 32GB, SSD: 1TB"),
        ("Ноутбук", "MSI Raider GE78", 1400000, 3, "Проц: i9, ОЗУ: 64GB, SSD: 2TB"),
        ("Ноутбук", "HP Spectre x360 14", 850000, 8, "Проц: Core Ultra 7, ОЗУ: 16GB, SSD: 1TB"),
        ("Ноутбук", "Acer Swift X 14", 700000, 12, "Проц: Ryzen 7, ОЗУ: 16GB, SSD: 512GB"),
        ("Ноутбук", "Huawei MateBook X Pro", 950000, 6, "Проц: Core Ultra 9, ОЗУ: 32GB, SSD: 1TB"),
        ("Ноутбук", "Razer Blade 16", 1600000, 4, "Проц: i9, ОЗУ: 32GB, SSD: 2TB"),

        # 📱 Планшеты (10 шт. - теперь с памятью!)
        ("Планшет", "Apple iPad Pro 13", 850000, 10, "Экран: 13', Память: 512GB, Связь: 5G"),
        ("Планшет", "Apple iPad Air 6", 450000, 15, "Экран: 11', Память: 256GB, Связь: Wi-Fi"),
        ("Планшет", "Samsung Galaxy Tab S10 Ultra", 620000, 8, "Экран: 14.6', Память: 512GB, Связь: 5G"),
        ("Планшет", "Samsung Galaxy Tab A10+", 180000, 20, "Экран: 11', Память: 128GB, Связь: Wi-Fi"),
        ("Планшет", "Xiaomi Pad 7 Pro", 280000, 15, "Экран: 11', Память: 256GB, Связь: Wi-Fi"),
        ("Планшет", "Lenovo Tab P13 Pro", 350000, 12, "Экран: 12.7', Память: 256GB, Связь: Wi-Fi"),
        ("Планшет", "Huawei MatePad Pro 13.2", 480000, 7, "Экран: 13.2', Память: 512GB, Связь: Wi-Fi"),
        ("Планшет", "Microsoft Surface Pro 11", 750000, 5, "Экран: 13', Память: 512GB, Связь: Wi-Fi"),
        ("Планшет", "Apple iPad mini 7", 320000, 18, "Экран: 8.3', Память: 128GB, Связь: Wi-Fi"),
        ("Планшет", "Honor Pad Magic", 250000, 14, "Экран: 12.1', Память: 256GB, Связь: Wi-Fi"),

        # 🎧 Наушники (10 шт.)
        ("Наушники", "Apple AirPods Pro 3", 140000, 30, "Тип: Bluetooth"),
        ("Наушники", "Apple AirPods Max 2", 350000, 10, "Тип: Bluetooth"),
        ("Наушники", "Sony WH-1000XM6", 200000, 15, "Тип: Bluetooth"),
        ("Наушники", "Samsung Galaxy Buds 3 Pro", 120000, 25, "Тип: Bluetooth"),
        ("Наушники", "Sennheiser Momentum 4", 180000, 12, "Тип: Bluetooth"),
        ("Наушники", "Bose QuietComfort Ultra", 220000, 8, "Тип: Bluetooth"),
        ("Наушники", "Nothing Ear (3)", 85000, 20, "Тип: Bluetooth"),
        ("Наушники", "Marshall Major V", 90000, 20, "Тип: Bluetooth"),
        ("Наушники", "Huawei FreeBuds Pro 4", 110000, 18, "Тип: Bluetooth"),
        ("Наушники", "JBL Tour One M2", 150000, 14, "Тип: Bluetooth"),

        # ⌚ Умные часы (10 шт.)
        ("Часы", "Apple Watch Series 11", 250000, 20, "Ремешок: Силикон"),
        ("Часы", "Apple Watch Ultra 3", 450000, 10, "Ремешок: Альпийская петля"),
        ("Часы", "Samsung Galaxy Watch 8", 180000, 15, "Ремешок: Эко-кожа"),
        ("Часы", "Garmin Fenix 8", 550000, 5, "Ремешок: Титан"),
        ("Часы", "Huawei Watch GT 5 Pro", 220000, 12, "Ремешок: Керамика"),
        ("Часы", "Google Pixel Watch 3", 190000, 10, "Ремешок: Спортивный"),
        ("Часы", "Amazfit GTR 5", 95000, 25, "Ремешок: Кожа"),
        ("Часы", "Xiaomi Watch 3 Pro", 130000, 18, "Ремешок: Фтороэластомер"),
        ("Часы", "Apple Watch SE 3", 150000, 30, "Ремешок: Нейлон"),
        ("Часы", "Suunto Race", 280000, 7, "Ремешок: Силикон"),

        # 🔌 Зарядные устройства (10 шт.)
        ("Зарядка", "Apple 35W Dual USB-C", 35000, 40, "Мощность: 35W, Порт: Type-C"),
        ("Зарядка", "Samsung 65W Trio", 38000, 30, "Мощность: 65W, Порт: Type-C"),
        ("Зарядка", "Ugreen Nexode Pro 100W", 45000, 25, "Мощность: 100W, Порт: Type-C"),
        ("Зарядка", "Anker Prime 100W GaN", 50000, 20, "Мощность: 100W, Порт: Type-C"),
        ("Зарядка", "Baseus 140W GaN5", 55000, 15, "Мощность: 140W, Порт: Type-C"),
        ("Зарядка", "Xiaomi 120W HyperCharge", 30000, 35, "Мощность: 120W, Порт: Type-C"),
        ("Зарядка", "Apple MagSafe Duo 2", 75000, 10, "Мощность: 15W, Порт: Беспроводная"),
        ("Зарядка", "Belkin BoostCharge Pro", 85000, 12, "Мощность: 15W, Порт: Беспроводная"),
        ("Зарядка", "Satechi 165W USB-C", 95000, 8, "Мощность: 165W, Порт: Type-C"),
        ("Зарядка", "Shargeek Retro 67W", 40000, 18, "Мощность: 67W, Порт: Type-C")
    ]

    print("⏳ Начинаю загрузку 60 товаров на склад...")

    # Передаем 5 параметров (Категория, Имя, Цена, Количество, Инфо)
    for p in products:
        db.add_to_db(p[0], p[1], p[2], p[3], p[4])

    print("\n" + "="*45)
    print(f"✅ Успешно загружено ровно {len(products)} устройств!")
    print("="*45)

if __name__ == "__main__":
    fill_database()