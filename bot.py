import telebot
from telebot import types
from database import DatabaseManager

TOKEN = "8761769499:AAH532Ms9fb6D4bwjdO5d_TpORCNaszkN58"

bot = telebot.TeleBot(TOKEN)
db = DatabaseManager()


# Функция, которая создает наши кнопки (чтобы использовать ее везде)
def get_category_keyboard():
    markup = types.InlineKeyboardMarkup(row_width=2)
    markup.add(
        types.InlineKeyboardButton("📱 Смартфоны", callback_data="cat_Смартфон"),
        types.InlineKeyboardButton("💻 Ноутбуки", callback_data="cat_Ноутбук"),
        types.InlineKeyboardButton("📱 Планшеты", callback_data="cat_Планшет"),
        types.InlineKeyboardButton("🎧 Наушники", callback_data="cat_Наушники"),
        types.InlineKeyboardButton("⌚ Часы", callback_data="cat_Часы"),
        types.InlineKeyboardButton("🔌 Зарядки", callback_data="cat_Зарядка")
    )
    return markup


@bot.message_handler(commands=['start', 'help'])
def send_welcome(message):
    text = (
        "👋 Привет! Добро пожаловать в наш магазин электроники.\n\n"
        "Нажми /catalog, чтобы открыть меню товаров."
    )
    bot.send_message(message.chat.id, text)


@bot.message_handler(commands=['catalog'])
def show_categories(message):
    # Отправляем сообщение и сразу прикрепляем к нему клавиатуру
    bot.send_message(message.chat.id, "👇 Выберите категорию товаров:", reply_markup=get_category_keyboard())


@bot.callback_query_handler(func=lambda call: call.data.startswith('cat_'))
def category_callback(call):
    category = call.data.split('_')[1]
    items = db.get_by_category(category)

    if not items:
        text = f"В категории '{category}' сейчас нет товаров 😔\nВыберите другую:"
    else:
        text = f"📦 КАТЕГОРИЯ: {category.upper()}\n\n"
        for item in items:
            price_formatted = f"{item[2]:,}".replace(',', ' ')
            text += f"🔹 {item[1]}\n💰 {price_formatted} ₸ | Ост: {item[3]} шт.\nℹ️ {item[4]}\n—\n"

        text += "👇 Что смотрим дальше?"

    # МАГИЯ ЗДЕСЬ: Отправляем список товаров и СНОВА прикрепляем к нему наши кнопки!
    bot.send_message(call.message.chat.id, text, reply_markup=get_category_keyboard())

    bot.answer_callback_query(call.id)


if __name__ == "__main__":
    print("🤖 Идеальный бот запущен! Ждем сообщений...")
    bot.infinity_polling()