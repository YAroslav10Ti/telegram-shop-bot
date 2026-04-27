import os
from telegram.ext import Application, CommandHandler, MessageHandler, filters, CallbackQueryHandler

from config import TOKEN
from handlers import start, show_catalog, show_orders, about_shop, contacts, handle_callback
from keyboards import get_main_keyboard

def main():
    """Запуск бота"""
    # Создаем приложение
    application = Application.builder().token(TOKEN).build()
    
    # Обработчики команд
    application.add_handler(CommandHandler("start", start))
    
    # Обработчики текстовых сообщений (кнопки меню)
    application.add_handler(MessageHandler(filters.Text("🛍️ Каталог"), show_catalog))
    application.add_handler(MessageHandler(filters.Text("🛒 Мои заказы"), show_orders))
    application.add_handler(MessageHandler(filters.Text("ℹ️ О магазине"), about_shop))
    application.add_handler(MessageHandler(filters.Text("📞 Контакты"), contacts))
    
    # Обработчик inline-кнопок
    application.add_handler(CallbackQueryHandler(handle_callback))
    
    # Запускаем бота
    print("🛍️ Магазин бот запущен!")
    application.run_polling()

if __name__ == '__main__':
    main()