from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder

from app.database.models import Category, Food
from app.middlewares.i18n import I18n


def get_language_keyboard() -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    builder.row(
        InlineKeyboardButton(text="🇺🇿 O'zbek tili", callback_data="lang:uz"),
        InlineKeyboardButton(text="🇷🇺 Русский", callback_data="lang:ru"),
        InlineKeyboardButton(text="🇬🇧 English", callback_data="lang:en"),
    )
    return builder.as_markup()


def get_main_menu_keyboard(i18n: I18n, locale: str) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    builder.row(InlineKeyboardButton(text=i18n("menu_button", locale), callback_data="menu"))
    builder.row(InlineKeyboardButton(text=i18n("contact_button", locale), callback_data="contact"))
    builder.row(InlineKeyboardButton(text=i18n("change_language", locale), callback_data="change_lang"))
    return builder.as_markup()


def get_categories_keyboard(categories: list[Category], i18n: I18n, locale: str) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    
    for category in categories:
        builder.row(InlineKeyboardButton(text=category.get_name(locale), callback_data=f"category:{category.id}"))
    
    builder.row(InlineKeyboardButton(text=i18n("main_menu_button", locale), callback_data="main_menu"))
    return builder.as_markup()


def get_foods_keyboard(foods: list[Food], category_id: int, i18n: I18n, locale: str) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    
    for food in foods:
        price_formatted = "{:,.0f}".format(food.price).replace(",", " ")
        builder.row(InlineKeyboardButton(
            text=f"{food.get_name(locale)} - {price_formatted} so'm",
            callback_data=f"food:{food.id}"
        ))
    
    builder.row(InlineKeyboardButton(text=i18n("back", locale), callback_data="menu"))
    builder.row(InlineKeyboardButton(text=i18n("main_menu_button", locale), callback_data="main_menu"))
    return builder.as_markup()


def get_food_detail_keyboard(category_id: int, i18n: I18n, locale: str) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    builder.row(InlineKeyboardButton(text=i18n("back", locale), callback_data=f"category:{category_id}"))
    builder.row(InlineKeyboardButton(text=i18n("main_menu_button", locale), callback_data="main_menu"))
    return builder.as_markup()


def get_contact_keyboard(i18n: I18n, locale: str) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    builder.row(InlineKeyboardButton(text=i18n("back", locale), callback_data="main_menu"))
    return builder.as_markup()
