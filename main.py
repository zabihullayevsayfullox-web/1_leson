
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import Command
import asyncio
from default_keyboard import main_keyboard, about_keyboard



API_TOKEN = "8210429093:AAHOCzpLR30tyPP4eGhkP7bzQoDlp74eKjM"
bot = Bot(token=API_TOKEN)
dp = Dispatcher()
photos = ["https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTH-5mFENZxMrFGxNvXcFNnRDHKCs_OWu0SMQ&s","https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRp_-sSJOVBav_NFXhx4Q7m1d7PbqWpsyZNaw&s","https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTTPxdx9ja0Z8RZynxsGPn1AdKmHp437-7oJz4nS2OnrTdlldh4w06zfyCz3pxpoJk8vyM&usqp=CAU","https://di-uploads-pod5.dealerinspire.com/elmhurstbmw/uploads/2023/05/Electric_2-1024x576.png","https://img.goodfon.ru/wallpaper/big/e/70/bmw-m5-staraya-bmv-angelskie.webp"]



@dp.message(Command("start"))
async def send_message(message: types.Message):
    await message.answer(text=f"Salom {message.from_user.full_name}",
                         reply_markup=main_keyboard())


@dp.message(F.text == "photo")
async def start_message(message: types.Message):
    for photo in photos:
        await message.answer_photo(photo=photo)



@dp.message(F.text == "help")
async def help_message(message: types.Message):
    await message.answer(text="men sizga qanday yordam bera olaman")

@dp.message(F.text == "about me")
async def send_message(message: types.Message):
    await message.answer(text="Men haqimda malumot",
                         reply_markup=about_keyboard())

@dp.message(F.text == "back")
async def send_message(message: types.Message):
    await message.answer(text="orqaga",
                         reply_markup=main_keyboard())


@dp.message(F.text == "fullname")
async def start_message(message: types.Message):
    await message.reply(text="zabixullayev sayfullox")

@dp.message(F.text == "job")
async def start_message(message: types.Message):
    await message.reply(text="pdp juniorda oqiyman")





async def main():
    await dp.start_polling(bot)


if __name__ == '__main__':
    asyncio.run(main())

