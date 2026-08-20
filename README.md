# Auto Repair Bot — Telegram-бот для клиентов автосервиса

Асинхронный Telegram-бот на Python (aiogram 3) для автоматизации взаимодействия с клиентами автосервиса: личный кабинет, запись на обслуживание, отслеживание статуса ремонта и согласование работ.

## Стек технологий

- **Язык**: Python 3.11+
- **Фреймворк**: aiogram 3.x
- **ORM / База данных**: SQLAlchemy 2.0 (модели пользователей, автомобилей, заявок и заказ-нарядов)
- **Конфигурация**: python-dotenv, Pydantic

## Структура проекта

```
auto_repair_bot/
├── bot/
│   ├── handlers.py    # Обработчики команд и кнопок
│   └── main.py        # Инициализация и запуск диспетчера
├── db/
│   └── models.py      # SQLAlchemy модели (User, Car, Appointment, RepairOrder)
├── run.py             # Точка входа
├── requirements.txt   # Зависимости
└── .env.example       # Шаблон конфигурации
```

## Установка и запуск

1. Клонировать репозиторий:
```bash
git clone https://github.com/Radik22223333/auto_repair_bot.git
cd auto_repair_bot
```

2. Создать и активировать виртуальное окружение:
```bash
python -m venv venv
# Windows:
venv\Scripts\activate
# Linux/macOS:
source venv/bin/activate
```

3. Установить зависимости:
```bash
pip install -r requirements.txt
```

4. Создать `.env` на основе `.env.example` и указать токен бота:
```env
TELEGRAM_BOT_TOKEN=ваш_токен_бота
```

5. Запустить бота:
```bash
python run.py
```
