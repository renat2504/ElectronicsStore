import sqlite3

class DatabaseManager:
    def __init__(self):
        # ВОТ ТУТ ДОБАВЛЯЕМ check_same_thread=False
        self.connection = sqlite3.connect("my_store.db", check_same_thread=False)
        self.cursor = self.connection.cursor()
        self.create_table()

    def create_table(self):
        # ВОТ ЗДЕСЬ ДОБАВЛЕНА КОЛОНКА category TEXT! Это очень важно.
        self.cursor.execute('''
                            CREATE TABLE IF NOT EXISTS tovar
                            (
                                category
                                TEXT,
                                name
                                TEXT,
                                price
                                INTEGER,
                                quantity
                                INTEGER,
                                info
                                TEXT
                            )
                            ''')
        self.connection.commit()

    def add_to_db(self, category, name, price, quantity, info):
        # Здесь 5 знаков вопроса, так как 5 параметров
        self.cursor.execute("INSERT INTO tovar VALUES (?, ?, ?, ?, ?)", (category, name, price, quantity, info))
        self.connection.commit()

    def get_all_items(self):
        self.cursor.execute("SELECT * FROM tovar")
        return self.cursor.fetchall()

    def get_by_category(self, category):
        # Ищем товары только конкретной категории
        self.cursor.execute("SELECT * FROM tovar WHERE category = ?", (category,))
        return self.cursor.fetchall()

    def sell_item(self, name, count):
        # Проверяем, сколько товара осталось на складе
        self.cursor.execute("SELECT quantity FROM tovar WHERE name = ?", (name,))
        result = self.cursor.fetchone()

        if result is None:
            print("❌ Ошибка: Такого товара нет в базе!")
        elif result[0] < count:
            print(f"❌ Ошибка: Недостаточно товара! На складе всего {result[0]} шт.")
        else:
            # Уменьшаем количество
            self.cursor.execute("UPDATE tovar SET quantity = quantity - ? WHERE name = ?", (count, name))
            self.connection.commit()
            print(f"✅ Успешная продажа! Списано: {count} шт.")

    def delete_product(self, name):
        self.cursor.execute("DELETE FROM tovar WHERE name = ?", (name,))
        self.connection.commit()
        print(f"🗑️ Товар '{name}' успешно удален!")