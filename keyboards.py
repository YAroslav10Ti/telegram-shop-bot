from telegram import ReplyKeyboardMarkup, InlineKeyboardMarkup, InlineKeyboardButton
from config import CATEGORIES, PRODUCTS

def get_main_keyboard():
    """Главное меню"""
    keyboard = [
        ["🛍️ Каталог", "🛒 Мои заказы"],
        ["ℹ️ О магазине", "📞 Контакты"]
    ]
    return ReplyKeyboardMarkup(keyboard, resize_keyboard=True)

def get_categories_keyboard():
    """Клавиатура категорий"""
    keyboard = []
    for category in CATEGORIES:
        count = len([p for p in PRODUCTS if p['category'] == category])
        keyboard.append([InlineKeyboardButton(f"{category} ({count})", callback_data=f"cat_{category}")])
    return InlineKeyboardMarkup(keyboard)

def get_products_keyboard(category):
    """Клавиатура товаров в категории"""
    keyboard = []
    category_products = [p for p in PRODUCTS if p['category'] == category]
    
    for product in category_products:
        keyboard.append([
            InlineKeyboardButton(
                f"{product['name']} - ${product['price']}", 
                callback_data=f"prod_{product['id']}"
            )
        ])
    
    keyboard.append([InlineKeyboardButton("🔙 Назад к категориям", callback_data="back_to_categories")])
    return InlineKeyboardMarkup(keyboard)

def get_product_detail_keyboard(product_id):
    """Клавиатура для товара"""
    keyboard = [
        [
            InlineKeyboardButton("🛒 Купить (1 шт)", callback_data=f"buy_{product_id}_1"),
            InlineKeyboardButton("🛒 Купить (2 шт)", callback_data=f"buy_{product_id}_2")
        ],
        [InlineKeyboardButton("🔙 Назад", callback_data="back_to_products")]
    ]
    return InlineKeyboardMarkup(keyboard)