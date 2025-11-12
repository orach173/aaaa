""" 
orachnftbot - Telegram bot (aiogram) interactive menu
WARNING: Keep this token secret. Do NOT publish this file or push token to public repos.
"""

import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.utils.keyboard import InlineKeyboardBuilder

TOKEN = "AF3WHQEQZAIGTDYAAAAB5N5WDSX3OZXSNEQKHBRR5BFMGGESI3O6DHS5VKF2FWX6MJLORGY"

bot = Bot(token=TOKEN, parse_mode="HTML")
dp = Dispatcher()

# --- Helpers to build keyboards ---
def main_menu_kb():
    kb = InlineKeyboardBuilder()
    kb.row(
        types.InlineKeyboardButton(text="💎 Купити NFT", callback_data="buy"),
        types.InlineKeyboardButton(text="💸 Продати NFT", callback_data="sell")
    )
    kb.row(
        types.InlineKeyboardButton(text="🎁 Подарувати", callback_data="gift"),
        types.InlineKeyboardButton(text="⚙️ Налаштування", callback_data="settings")
    )
    kb.row(
        types.InlineKeyboardButton(text="📄 Детальніше", url="https://t.me/orachxxx")
    )
    return kb.as_markup()

def buy_menu_kb():
    kb = InlineKeyboardBuilder()
    kb.row(
        types.InlineKeyboardButton(text="NFT #1", callback_data="buy_n1"),
        types.InlineKeyboardButton(text="NFT #2", callback_data="buy_n2")
    )
    kb.row(types.InlineKeyboardButton(text="Назад", callback_data="back"))
    return kb.as_markup()

def sell_menu_kb():
    kb = InlineKeyboardBuilder()
    kb.row(
        types.InlineKeyboardButton(text="NFT #1", callback_data="sell_n1"),
        types.InlineKeyboardButton(text="NFT #2", callback_data="sell_n2")
    )
    kb.row(types.InlineKeyboardButton(text="Назад", callback_data="back"))
    return kb.as_markup()

def gift_menu_kb():
    kb = InlineKeyboardBuilder()
    kb.row(
        types.InlineKeyboardButton(text="Ввести користувача", callback_data="gift_enter")
    )
    kb.row(types.InlineKeyboardButton(text="Назад", callback_data="back"))
    return kb.as_markup()

def confirm_payment_kb(webapp_url: str = None):
    kb = InlineKeyboardBuilder()
    kb.row(
        types.InlineKeyboardButton(text="Оплатити TON (відкрити WebApp)", url=webapp_url or "https://t.me/orachnftbot")
    )
    kb.row(types.InlineKeyboardButton(text="Оплатити Stars (в WebApp)", callback_data="pay_stars"))
    kb.row(types.InlineKeyboardButton(text="Назад", callback_data="back"))
    return kb.as_markup()

# --- Handlers ---
@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    await message.answer("👋 Вітаю в orachNFT! Оберіть дію:", reply_markup=main_menu_kb())

@dp.callback_query(lambda c: c.data == "buy")
async def callback_buy(callback: types.CallbackQuery):
    await callback.message.answer("💎 Оберіть NFT для покупки 👇", reply_markup=buy_menu_kb())
    await callback.answer()

@dp.callback_query(lambda c: c.data == "sell")
async def callback_sell(callback: types.CallbackQuery):
    await callback.message.answer("💸 Виберіть NFT, який хочете продати 👇", reply_markup=sell_menu_kb())
    await callback.answer()

@dp.callback_query(lambda c: c.data == "gift")
async def callback_gift(callback: types.CallbackQuery):
    await callback.message.answer("🎁 Кому хочете подарувати NFT? Введіть username або натисніть кнопку.", reply_markup=gift_menu_kb())
    await callback.answer()

@dp.callback_query(lambda c: c.data == "settings")
async def callback_settings(callback: types.CallbackQuery):
    await callback.message.answer("⚙️ Налаштування:\n- Тут можна додати налаштування бота пізніше.")
    await callback.answer()

@dp.callback_query(lambda c: c.data == "back")
async def callback_back(callback: types.CallbackQuery):
    try:
        await callback.message.delete_reply_markup()
    except:
        pass
    await callback.message.answer("Повертаємось в головне меню:", reply_markup=main_menu_kb())
    await callback.answer()

# Buy item handlers
@dp.callback_query(lambda c: c.data in ["buy_n1", "buy_n2"])
async def callback_buy_item(callback: types.CallbackQuery):
    item = "NFT #1" if callback.data == "buy_n1" else "NFT #2"
    text = f"Ви обрали <b>{item}</b> для покупки.\nОбирай спосіб оплати:"
    webapp_url = "https://orachnft.vercel.app"  # change if needed
    await callback.message.answer(text, reply_markup=confirm_payment_kb(webapp_url))
    await callback.answer()

# Sell item handlers
@dp.callback_query(lambda c: c.data in ["sell_n1", "sell_n2"])
async def callback_sell_item(callback: types.CallbackQuery):
    item = "NFT #1" if callback.data == "sell_n1" else "NFT #2"
    text = f"Ви обрали <b>{item}</b> для продажу.\nНадішліть адресу гаманця для отримання оплати (EQ...):"
    await callback.message.answer(text)
    await callback.answer()

# Gift handlers
@dp.callback_query(lambda c: c.data == "gift_enter")
async def callback_gift_enter(callback: types.CallbackQuery):
    await callback.message.answer("Введіть username отримувача у форматі @username або його TON-адресу (EQ...):")
    await callback.answer()

# Pay stars placeholder
@dp.callback_query(lambda c: c.data == "pay_stars")
async def callback_pay_stars(callback: types.CallbackQuery):
    await callback.message.answer("Щоб оплатити Stars — відкрийте WebApp orachNFT і оберіть оплату Stars там.")
    await callback.answer()

# handle plain text messages (e.g., user enters recipient or seller address)
@dp.message()
async def handle_text(message: types.Message):
    text = message.text.strip()
    if text.startswith('@'):
        await message.reply(f"Готово — буде надіслано повідомлення про подарунок користувачу {text}.", reply_markup=main_menu_kb())
    elif text.upper().startswith('EQ'):
        await message.reply(f"Отримано TON-адресу: {text}. Прочекайте платіж або надішліть відповідний інвойс.", reply_markup=main_menu_kb())
    else:
        await message.reply("Отримав текст: " + text, reply_markup=main_menu_kb())

# --- Startup ---
async def main():
    try:
        print("Starting bot...")
        await dp.start_polling(bot)
    finally:
        await bot.session.close()

if __name__ == "__main__":
    asyncio.run(main())
