import os
import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import CommandStart
from aiogram.utils.keyboard import InlineKeyboardBuilder

TOKEN = os.getenv("BOT_TOKEN")
CHANNELS = ["@maniakad", "@deepsunnmix"]

bot = Bot(token=TOKEN)
dp = Dispatcher()

def subscribe_keyboard():
    kb = InlineKeyboardBuilder()
    kb.button(text="Подписаться на MANIAKAD", url="https://t.me/maniakad")
    kb.button(text="Подписаться на DEEPSUNNMIX", url="https://t.me/deepsunnmix")
    kb.button(text="Проверить подписку", callback_data="check")
    kb.adjust(1)
    return kb.as_markup()

async def subscribed(user_id):
    for channel in CHANNELS:
        try:
            member = await bot.get_chat_member(channel, user_id)
            if member.status not in ["member", "administrator", "creator"]:
                return False
        except Exception:
            return False
    return True

@dp.message(CommandStart())
async def start(message: types.Message):
    if await subscribed(message.from_user.id):
        await message.answer("Добро пожаловать! 🎤\nВыбирай раздел: Пресеты для вокала")
    else:
        await message.answer(
            "Чтобы пользоваться ботом, подпишись на оба канала:",
            reply_markup=subscribe_keyboard()
        )

@dp.callback_query(lambda c: c.data == "check")
async def check(callback: types.CallbackQuery):
    if await subscribed(callback.from_user.id):
        await callback.message.edit_text("Подписка подтверждена! 🎤\nНапиши /start")
    else:
        await callback.answer("Ты подписан не на все каналы!", show_alert=True)

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
