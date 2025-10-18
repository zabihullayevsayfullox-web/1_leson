from aiogram.utils.keyboard import ReplyKeyboardMarkup, KeyboardButton


def main_keyboard():
    button = KeyboardButton(text="kompaniya haqida")
    button2 = KeyboardButton(text="filimlar ")
    button3 = KeyboardButton(text="bosh ish orin")
    button4 = KeyboardButton(text="menu")
    button5 = KeyboardButton(text="yangiliklar")
    button6 = KeyboardButton(text="kontakt/manzil")
    button7 = KeyboardButton(text="til"
                             )
    rkm = ReplyKeyboardMarkup(
        keyboard=[
            [button, button2],
            [button3],
            [button4, button5,
            [button6, button7]
             ]
        ],
        resize_keyboard=True
    )
    return rkm


def about_keyboard():
    button = KeyboardButton(text="fullname")
    button2 = KeyboardButton(text="photo")
    button3 = KeyboardButton(text="job")
    button4 = KeyboardButton(text="back")
    rkm = ReplyKeyboardMarkup(
        keyboard=[
            [button, button2, button3],
            [button4]
        ],
        resize_keyboard=True
    )
    return rkm
