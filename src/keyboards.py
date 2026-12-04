from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton

replay_btn = ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text='Python')],
    [KeyboardButton(text='Java')],
    [KeyboardButton(text='JavaScript')],

], resize_keyboard=True, input_field_placeholder="Выберите язык програмирования")

inline_btn = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="Документация Python",url='https://docs.python.org/3/')],
    [InlineKeyboardButton(text="Документация Java", url='https://www.java.com/ru/')],
    [InlineKeyboardButton(text="Документация JavaScript", url='https://developer.mozilla.org/ru/docs/Web/JavaScriptx`')]

])