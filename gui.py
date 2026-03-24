import customtkinter as ctk
from database import DatabaseManager

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class StoreApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.db = DatabaseManager()

        self.title("Магазин Электроники")
        self.geometry("1050x600")  # Сделал окно чуть шире

        # === ЛЕВАЯ ПАНЕЛЬ (МЕНЮ) ===
        self.sidebar = ctk.CTkFrame(self, width=220, corner_radius=0)
        self.sidebar.pack(side="left", fill="y")

        self.logo = ctk.CTkLabel(self.sidebar, text="🛒 МЕНЮ", font=ctk.CTkFont(size=20, weight="bold"))
        self.logo.pack(pady=20, padx=20)

        # 1. Фильтр по категориям
        self.category_var = ctk.StringVar(value="Все товары")
        self.category_menu = ctk.CTkOptionMenu(
            self.sidebar,
            values=["Все товары", "Смартфон", "Ноутбук", "Планшет", "Наушники", "Часы", "Зарядка"],
            command=self.show_items,
            variable=self.category_var
        )
        self.category_menu.pack(pady=(10, 30), padx=20)

        # 2. Кнопка Добавления
        self.btn_add = ctk.CTkButton(self.sidebar, text="➕ Добавить товар", command=self.open_add_window)
        self.btn_add.pack(pady=10, padx=20)

        # 3. Кнопка Продажи (Зеленая)
        self.btn_sell = ctk.CTkButton(self.sidebar, text="💳 Продать товар", fg_color="#2E7D32", hover_color="#1B5E20",
                                      command=self.sell_item_dialog)
        self.btn_sell.pack(pady=10, padx=20)

        # 4. Кнопка Удаления (Красная)
        self.btn_del = ctk.CTkButton(self.sidebar, text="🗑 Удалить товар", fg_color="#C62828", hover_color="#b71c1c",
                                     command=self.delete_item_dialog)
        self.btn_del.pack(pady=10, padx=20)

        # === ПРАВАЯ ПАНЕЛЬ (ЭКРАН) ===
        self.main_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.main_frame.pack(side="right", fill="both", expand=True, padx=20, pady=20)

        self.textbox = ctk.CTkTextbox(self.main_frame, font=ctk.CTkFont(size=14))
        self.textbox.pack(fill="both", expand=True)

        # При запуске сразу показываем все товары
        self.show_items("Все товары")

        # --- ФУНКЦИИ ИНТЕРФЕЙСА ---

    def print_to_screen(self, text):
        """Очищает экран и пишет новый текст"""
        self.textbox.delete("0.0", "end")
        self.textbox.insert("0.0", text)

    def show_items(self, choice):
        """Выводит товары в зависимости от фильтра"""
        if choice == "Все товары":
            items = self.db.get_all_items()
        else:
            items = self.db.get_by_category(choice)

        if not items:
            self.print_to_screen(f"Категория '{choice}' пуста.")
            return

        result = f"📦 СПИСОК: {choice.upper()}\n" + "—" * 75 + "\n"
        for i in items:
            result += f"🔹 [{i[0]}] {i[1]} | {i[2]} ₸ | Ост: {i[3]} шт. | {i[4]}\n"
        self.print_to_screen(result)

    def delete_item_dialog(self):
        """Всплывающее окно для удаления"""
        dialog = ctk.CTkInputDialog(text="Введите точное название товара для удаления:", title="Удалить")
        name = dialog.get_input()
        if name:
            self.db.delete_product(name)
            self.show_items(self.category_var.get())  # Обновляем экран
            self.textbox.insert("end", f"\n\n✅ Товар '{name}' удален!")

    def sell_item_dialog(self):
        """Всплывающие окна для продажи"""
        dialog_name = ctk.CTkInputDialog(text="Введите название проданного товара:", title="Продажа")
        name = dialog_name.get_input()
        if name:
            dialog_count = ctk.CTkInputDialog(text=f"Сколько штук '{name}' продано?:", title="Количество")
            count_str = dialog_count.get_input()
            if count_str and count_str.isdigit():
                self.db.sell_item(name, int(count_str))
                self.show_items(self.category_var.get())  # Обновляем экран
                self.textbox.insert("end", f"\n\n✅ Оформлена продажа: {name} ({count_str} шт.)")

    def open_add_window(self):
        """Отдельное красивое окно для добавления товара"""
        add_win = ctk.CTkToplevel(self)
        add_win.title("Новый товар")
        add_win.geometry("400x480")
        add_win.attributes("-topmost", True)  # Окно всегда поверх главного

        ctk.CTkLabel(add_win, text="Категория:").pack(pady=(15, 0))
        cat_cb = ctk.CTkOptionMenu(add_win, values=["Смартфон", "Ноутбук", "Планшет", "Наушники", "Часы", "Зарядка"])
        cat_cb.pack()

        ctk.CTkLabel(add_win, text="Название модели:").pack(pady=(10, 0))
        name_entry = ctk.CTkEntry(add_win, width=300)
        name_entry.pack()

        ctk.CTkLabel(add_win, text="Цена (₸):").pack(pady=(10, 0))
        price_entry = ctk.CTkEntry(add_win, width=300)
        price_entry.pack()

        ctk.CTkLabel(add_win, text="Количество:").pack(pady=(10, 0))
        qty_entry = ctk.CTkEntry(add_win, width=300)
        qty_entry.pack()

        ctk.CTkLabel(add_win, text="Характеристики (Память, Цвет и т.д.):").pack(pady=(10, 0))
        info_entry = ctk.CTkEntry(add_win, width=300, placeholder_text="Например: 256GB, Синий")
        info_entry.pack()

        def save_new_item():
            c = cat_cb.get()
            n = name_entry.get()
            p = price_entry.get()
            q = qty_entry.get()
            i = info_entry.get()

            # Проверяем, что ввели цифры в цену и количество
            if n and p.isdigit() and q.isdigit():
                self.db.add_to_db(c, n, int(p), int(q), i)
                self.show_items(self.category_var.get())  # Обновляем экран
                add_win.destroy()  # Закрываем окошко

        ctk.CTkButton(add_win, text="Сохранить в базу", command=save_new_item).pack(pady=25)


if __name__ == "__main__":
    app = StoreApp()
    app.mainloop()