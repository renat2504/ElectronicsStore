class Product:

    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def display_info(self):
        # Используем символ тенге для реалистичности
        print(f"📦 Товар: {self.name} | Цена: {self.price} ₸ | В наличии: {self.quantity} шт.")


class Smartphone(Product):
    """Класс для смартфонов."""
    def __init__(self, name, price, quantity, memory):
        super().__init__(name, price, quantity)
        self.memory = memory

    def display_info(self):
        print(f"📱 Смартфон: {self.name} | Память: {self.memory} ГБ | Цена: {self.price} ₸ | В наличии: {self.quantity} шт.")


class Laptop(Product):
    """Класс для ноутбуков."""
    def __init__(self, name, price, quantity, processor, ram):
        super().__init__(name, price, quantity)
        self.processor = processor
        self.ram = ram

    def display_info(self):
        print(f"💻 Ноутбук: {self.name} | Процессор: {self.processor} | ОЗУ: {self.ram} ГБ | Цена: {self.price} ₸")


class Tablet(Product):
    """Класс для планшетов."""
    def __init__(self, name, price, quantity, connection_type):
        super().__init__(name, price, quantity)
        self.connection_type = connection_type

    def display_info(self):
        print(f"📱 Планшет: {self.name} | Связь: {self.connection_type} | Цена: {self.price} ₸")


class Headphones(Product):
    """Класс для наушников."""
    def __init__(self, name, price, quantity, is_wireless, battery_life):
        super().__init__(name, price, quantity)
        self.type_str = "Беспроводные" if is_wireless else "Проводные"
        self.battery_life = battery_life

    def display_info(self):
        print(f"🎧 Наушники: {self.name} | Тип: {self.type_str} | Батарея: {self.battery_life} ч. | Цена: {self.price} ₸")


class SmartWatch(Product):
    """Класс для умных часов."""
    def __init__(self, name, price, quantity, strap_material):
        super().__init__(name, price, quantity)
        self.strap_material = strap_material

    def display_info(self):
        print(f"⌚ Умные часы: {self.name} | Ремешок: {self.strap_material} | Цена: {self.price} ₸")


class Charger(Product):
    """Класс для зарядных устройств."""
    def __init__(self, name, price, quantity, power_w, connector):
        super().__init__(name, price, quantity)
        self.power_w = power_w
        self.connector = connector

    def display_info(self):
        print(f"🔌 Зарядка: {self.name} | {self.power_w}W | Разъем: {self.connector} | Цена: {self.price} ₸")

if __name__ == "__main__":
    print("--- ДОБРО ПОЖАЛОВАТЬ В МАГАЗИН ЭЛЕКТРОНИКИ (РК) ---")

    phone = Smartphone("iPhone 17 Pro", 580000, 10, 256)
    laptop = Laptop("MacBook Air M2", 520000, 5, "M2", 8)
    tablet = Tablet("iPad Pro 11", 480000, 7, "Wi-Fi")
    headphones = Headphones("AirPods Pro 2", 125000, 15, True, 6)
    watch = SmartWatch("Apple Watch S9", 210000, 8, "Силикон")
    charger = Charger("20W USB-C Adapter", 12000, 30, 20, "Type-C")

    items = [phone, laptop, tablet, headphones, watch, charger]
    for item in items:
        item.display_info()
    print("------------------------------------------------------------------------------------")