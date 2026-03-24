from database import DatabaseManager


def main():
    db = DatabaseManager()

    while True:
        print("\n" + "=" * 30)
        print("🛒 МАГАЗИН ЭЛЕКТРОНИКИ (РК)")
        print("=" * 30)
        print("1. Добавить Смартфон (Память/Цвет)")
        print("2. Добавить Ноутбук (Процессор/ОЗУ)")
        print("3. Добавить Планшет (Экран/Связь)")
        print("4. Добавить Наушники (Подключение)")
        print("5. Добавить Часы (Ремешок)")
        print("6. Добавить Зарядку (Мощность)")
        print("-" * 30)
        print("7. ПОКАЗАТЬ ТОВАРЫ (Все или по разделам)")  # Изменили название
        print("8. УДАЛИТЬ ТОВАР")
        print("9. ПРОДАТЬ ТОВАР")  # Добавили новый пункт
        print("0. ВЫХОД")
        print("=" * 30)

        choice = input("\nВыберите действие: ")

        if choice in ["1", "2", "3", "4", "5", "6"]:
            name = input("Название модели: ")
            price = int(input("Цена (₸): "))
            qty = int(input("Количество: "))

            # Добавили переменную category, чтобы база знала раздел
            category = ""

            if choice == "1":  # Смартфон
                category = "Смартфон"
                memory = input("Память (ГБ): ")
                color = input("Цвет: ")
                info = f"{memory}GB, Цвет: {color}"


            elif choice == "2":  # Ноутбук
                category = "Ноутбук"
                cpu = input("Процессор: ")
                ram = input("Оперативная память (ГБ): ")
                ssd = input("Объем накопителя (SSD): ")
                info = f"Проц: {cpu}, ОЗУ: {ram}GB, SSD: {ssd}"


            elif choice == "3":  # Планшет
                category = "Планшет"
                screen = input("Диагональ экрана: ")
                memory = input("Встроенная память (ГБ): ")
                net = input("Связь (Wi-Fi/LTE/5G): ")
                info = f"Экран: {screen}', Память: {memory}GB, Связь: {net}"

            elif choice == "4":  # Наушники
                category = "Наушники"
                conn = input("Подключение (Bluetooth/Провод): ")
                info = f"Тип: {conn}"

            elif choice == "5":  # Часы
                category = "Часы"
                strap = input("Материал ремешка: ")
                info = f"Ремешок: {strap}"

            elif choice == "6":  # Зарядка
                category = "Зарядка"
                watt = input("Мощность (W): ")
                port = input("Разъем (Type-C/Lightning): ")
                info = f"Мощность: {watt}W, Порт: {port}"

            # Сохраняем в базу (передаем category первым параметром)
            db.add_to_db(category, name, price, qty, info)

        elif choice == "7":
            print("\n1. Все | 2. Смартфоны | 3. Ноутбуки | 4. Планшеты | 5. Наушники | 6. Часы | 7. Зарядки")
            f_choice = input("Какие товары показать? (введите цифру): ")

            cats = {"2": "Смартфон", "3": "Ноутбук", "4": "Планшет", "5": "Наушники", "6": "Часы", "7": "Зарядка"}

            if f_choice == "1":
                items = db.get_all_items()
            elif f_choice in cats:
                items = db.get_by_category(cats[f_choice])  # Вызываем поиск по категории
            else:
                print("❌ Ошибка: Неверный выбор фильтра.")
                continue

            print("\n" + "—" * 50)
            print("📦 ТОВАРЫ НА СКЛАДЕ:")
            if not items:
                print("Ничего не найдено.")
            else:
                for i in items:
                    # i[0] - категория, i[1] - имя, i[2] - цена, i[3] - кол-во, i[4] - инфо
                    print(f"🔹 [{i[0]}] {i[1]} | {i[2]} ₸ | Ост: {i[3]} шт. | {i[4]}")
            print("—" * 50)

        elif choice == "8":
            name_to_del = input("\nВведите ТОЧНОЕ название товара для удаления: ")
            db.delete_product(name_to_del)

        elif choice == "9":
            name_to_sell = input("\nВведите название проданного товара: ")
            count_to_sell = int(input("Сколько штук продано?: "))
            db.sell_item(name_to_sell, count_to_sell)

        elif choice == "0":
            print("Сау болыңыз! Программа завершена.")
            break


if __name__ == "__main__":
    main()