# Telegram Shop Bot

Telegram-бот интернет-магазина с каталогом товаров, оформлением заказов и сохранением данных в SQLite.

---

## Функциональность

- Каталог товаров
- Категории товаров
- Просмотр карточки товара
- Оформление заказа
- История заказов пользователя
- Регистрация пользователя при `/start`
- Главное меню и inline-кнопки
- Сохранение заказов в SQLite

---

## Технологии

- Python
- python-telegram-bot
- SQLite
- python-dotenv

---

## Структура проекта

```text
telegram-shop-bot/
├── bot.py
├── config.py
├── database.py
├── handlers.py
├── keyboards.py
├── requirements.txt
├── README.md
├── .env.example
└── .gitignore