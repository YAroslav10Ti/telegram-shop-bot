import os
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv('TELEGRAM_BOT_TOKEN')

# Данные магазина
SHOP_NAME = "🍏 Apple Store"
SUPPORT_CONTACT = "@support"

# Товары (в памяти для простоты)
PRODUCTS = [
    {
        "id": 1,
        "name": "iPhone 15",
        "price": 999.99,
        "category": "📱 Телефоны",
        "stock": 10,
        "description": "Новый iPhone 15 с улучшенной камерой"
    },
    {
        "id": 2, 
        "name": "MacBook Air",
        "price": 1299.99,
        "category": "💻 Ноутбуки",
        "stock": 5,
        "description": "MacBook Air с чипом M2"
    },
    {
        "id": 3,
        "name": "AirPods Pro", 
        "price": 249.99,
        "category": "🎧 Наушники",
        "stock": 15,
        "description": "Беспроводные наушники с шумоподавлением"
    }
]

CATEGORIES = ["📱 Телефоны", "💻 Ноутбуки", "🎧 Наушники"]