from telegram import Update
from telegram.ext import ContextTypes, CallbackQueryHandler
from config import PRODUCTS, SHOP_NAME, SUPPORT_CONTACT
from database import Database
from keyboards import get_main_keyboard, get_categories_keyboard, get_products_keyboard, get_product_detail_keyboard

db = Database()

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Команда /start"""
    user = update.effective_user
    
    # Регистрируем пользователя
    db.add_user(user.id, user.username, user.first_name)
    
    welcome_text = f"""
🛍️ **{SHOP_NAME}**

Привет, {user.first_name}! Добро пожаловать в наш магазин.

Здесь вы можете купить оригинальную технику Apple по лучшим ценам!

💡 **Что умеет бот:**
• 🛍️ Просмотр каталога товаров
• 🛒 Быстрое оформление заказов  
• 📋 История ваших покупок

Выберите действие в меню ниже 👇
    """
    
    await update.message.reply_text(welcome_text, reply_markup=get_main_keyboard())

async def show_catalog(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Показать каталог"""
    await update.message.reply_text(
        "🛍️ **Выберите категорию:**",
        reply_markup=get_categories_keyboard()
    )

async def show_orders(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Показать заказы пользователя"""
    user_id = update.effective_user.id
    orders = db.get_user_orders(user_id)
    
    if not orders:
        await update.message.reply_text("📭 У вас еще нет заказов")
        return
    
    orders_text = "📋 **Ваши заказы:**\n\n"
    
    for order in orders:
        orders_text += f"📦 {order[3]} (x{order[4]})\n"
        orders_text += f"💵 ${order[5]:.2f}\n"
        orders_text += f"📅 {order[7][:10]}\n"
        orders_text += f"📊 Статус: {order[6]}\n\n"
    
    await update.message.reply_text(orders_text)

async def about_shop(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Информация о магазине"""
    about_text = f"""
🏪 **{SHOP_NAME}**

Мы специализируемся на продаже оригинальной техники Apple.

✅ **Наши преимущества:**
• 100% оригинальная продукция
• Гарантия 1 год
• Быстрая доставка
• Техническая поддержка

🕐 **Время работы:**
Пн-Пт: 9:00-21:00
Сб-Вс: 10:00-20:00
    """
    await update.message.reply_text(about_text)

async def contacts(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Контакты магазина"""
    contacts_text = f"""
📞 **Контакты**

Для связи с нами:
💬 Поддержка: {SUPPORT_CONTACT}
📧 Email: support@applestore.com
📍 Адрес: г. Москва, ул. Примерная, 123

🚚 **Доставка:**
• По Москве - 1-2 дня
• По России - 3-7 дней
• Самовывоз: пн-пт 10:00-20:00
    """
    await update.message.reply_text(contacts_text)

# Обработчики callback запросов (нажатия на кнопки)
async def handle_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Обработка нажатий на inline-кнопки"""
    query = update.callback_query
    await query.answer()
    
    data = query.data
    
    if data.startswith("cat_"):
        # Показать товары категории
        category = data[4:]  # Убираем "cat_"
        await query.edit_message_text(
            f"📦 **Товары в категории {category}:**",
            reply_markup=get_products_keyboard(category)
        )
    
    elif data.startswith("prod_"):
        # Показать детали товара
        product_id = int(data[5:])  # Убираем "prod_"
        product = next((p for p in PRODUCTS if p['id'] == product_id), None)
        
        if product:
            product_text = f"""
📦 **{product['name']}**

💵 Цена: ${product['price']:.2f}
📝 {product['description']}
📊 В наличии: {product['stock']} шт.
🎯 Категория: {product['category']}
            """
            await query.edit_message_text(
                product_text,
                reply_markup=get_product_detail_keyboard(product_id)
            )
    
    elif data.startswith("buy_"):
        # Оформление заказа
        _, product_id, quantity = data.split("_")
        product_id = int(product_id)
        quantity = int(quantity)
        
        user_id = query.from_user.id
        success = db.create_order(user_id, product_id, quantity)
        
        if success:
            product = next((p for p in PRODUCTS if p['id'] == product_id))
            await query.edit_message_text(
                f"✅ **Заказ оформлен!**\n\n"
                f"📦 Товар: {product['name']}\n"
                f"🔢 Количество: {quantity} шт.\n"
                f"💵 Сумма: ${product['price'] * quantity:.2f}\n\n"
                f"📞 С вами свяжется наш менеджер в течение 15 минут для подтверждения заказа."
            )
        else:
            await query.edit_message_text("❌ Произошла ошибка при оформлении заказа")
    
    elif data == "back_to_categories":
        # Назад к категориям
        await query.edit_message_text(
            "🛍️ **Выберите категорию:**",
            reply_markup=get_categories_keyboard()
        )
    
    elif data == "back_to_products":
        # Назад к товарам (нужно знать категорию)
        # В реальном боте нужно хранить контекст
        await query.edit_message_text(
            "🛍️ **Выберите категорию:**",
            reply_markup=get_categories_keyboard()
        )