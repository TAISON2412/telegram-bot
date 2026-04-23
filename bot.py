import asyncio
import requests
from aiogram import Bot, Dispatcher, types
from aiogram.filters import CommandStart
from aiogram.types import Message
from aiogram.client.default import DefaultBotProperties

TOKEN = "8760442070:AAGez_kvJNrXNsv92alqs1acMHHBIDxUOs8"
CHANNEL = "@halyava_ali_shop_ua"

bot = Bot(token=TOKEN, default=DefaultBotProperties(parse_mode="HTML"))
dp = Dispatcher()

# 🔥 анти-дублікати
posted_links = set()


def clean_link(text: str):
    if not text:
        return None
    text = text.strip()

    # беремо тільки перше посилання
    if "http" in text:
        return text.split()[0]

    return None


def get_data(url: str):
    try:
        r = requests.get(url, timeout=10, headers={"User-Agent": "Mozilla/5.0"})
        html = r.text

        title = "🔥 Топ товар з AliExpress"
        if "<title>" in html:
            title = html.split("<title>")[1].split("</title>")[0]

        image = None
        if 'property="og:image"' in html:
            image = html.split('property="og:image" content="')[1].split('"')[0]

        return title[:100], image
    except:
        return "🔥 Топ товар", None


@dp.message(CommandStart())
async def start(message: Message):
    await message.answer("Кинь реферальну ссылку — я запощу в канал.")


@dp.message()
async def handle(message: Message):
    link = clean_link(message.text)

    if not link:
        await message.answer("❌ Кинь нормальну ссылку")
        return

    # ❌ якщо вже постили — не повторюємо
    if link in posted_links:
        await message.answer("⚠️ Вже було запощено")
        return

    title, image = get_data(link)

    text = f"""🔥 {title}

💰 Вигідна пропозиція
⚡ Не пропусти

👇 Купити:"""

    kb = types.InlineKeyboardMarkup(
        inline_keyboard=[
            [types.InlineKeyboardButton(text="🛒 Купити", url=link)]
        ]
    )

    try:
        if image:
            await bot.send_photo(chat_id=CHANNEL, photo=image, caption=text, reply_markup=kb)
        else:
            await bot.send_message(chat_id=CHANNEL, text=text, reply_markup=kb)

        # ✅ запам’ятали
        posted_links.add(link)

        await message.answer("✅ Запощено")

    except Exception as e:
        await message.answer(f"❌ Помилка: {e}")


async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())