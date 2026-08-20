from aiogram import Router, F
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton
from aiogram.filters import CommandStart

router = Router()

def get_main_keyboard():
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="📝 Записаться на ремонт")],
            [KeyboardButton(text="🚗 Мой гараж"), KeyboardButton(text="📊 Мои ремонты")],
            [KeyboardButton(text="💬 Связь с мастером"), KeyboardButton(text="ℹ️ О нас")]
        ],
        resize_keyboard=True
    )

@router.message(CommandStart())
async def cmd_start(message: Message):
    text = (
        f"Здравствуйте, {message.from_user.first_name}! 👋\n\n"
        "Добро пожаловать в личный кабинет нашего автосервиса.\n"
        "Здесь вы можете:\n"
        "• Записаться на обслуживание\n"
        "• Следить за статусом вашего ремонта\n"
        "• Согласовывать работы и запчасти\n"
        "• Просматривать историю ваших авто\n\n"
        "Выберите нужное действие в меню ниже 👇"
    )
    await message.answer(text, reply_markup=get_main_keyboard())

@router.message(F.text == "📝 Записаться на ремонт")
async def cmd_book(message: Message):
    await message.answer("🛠️ Модуль записи в разработке. Скоро здесь можно будет выбрать машину, услугу и удобное время!")

@router.message(F.text == "🚗 Мой гараж")
async def cmd_garage(message: Message):
    await message.answer("🚘 Ваш гараж пока пуст. В будущих обновлениях вы сможете добавить сюда свои автомобили.")

@router.message(F.text == "📊 Мои ремонты")
async def cmd_repairs(message: Message):
    await message.answer("📋 У вас пока нет активных ремонтов. Когда вы сдадите авто в сервис, здесь появится статус работы в реальном времени.")
