import asyncio
import os
import re
import requests
from aiogram import Bot, Dispatcher, types

TOKEN =  "8760442070:AAGez_kvJNrXNsv92alqs1acMHHBIDxUOs8"
CHANNEL = "@halyava_ali_shop_ua"


bot = Bot(token=TOKEN)
dp = Dispatcher()

def get_image(link):
    try:
        r = requests.get(link, timeout=5)
        html = r.text

        img = re.search(r'<meta property="og:image" content="(.*?)"', html)
        if img:
            return img.group(1)
    except:
        return None

def make_text():
    return """🔥 Халява з AliExpress

🔥🔥 Топ товар

💰 Вигідна пропозиція  
⚡ Не пропусти  

👇 Купити:"""

@dp.message()
async def handler(msg: types.Message):
    if not msg.text:
        return

    link = re.findall(r'(https?://\S+)', msg.text)
    if not link:
        return

    link = link[0]

    keyboard = types.InlineKeyboardMarkup(
        inline_keyboard=[
            [types.InlineKeyboardButton(text="🛒 Купити", url=link)]
        ]
    )

    caption = make_text()
    image = get_image(link)

    try:
        if image:
            await bot.send_photo(
                CHANNEL,
                photo=image,
                caption=caption,
                reply_markup=keyboard
            )
        else:
            await bot.send_message(
                CHANNEL,
                caption,
                reply_markup=keyboard,
                disable_web_page_preview=True
            )

        await msg.answer("✅ Як у топ каналів")

    except Exception as e:
        await msg.answer(f"❌ {e}")

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
