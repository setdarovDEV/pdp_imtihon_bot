from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from aiogram.filters import CommandStart

from app.config import RESTAURANT_PHONE
from app.database import (
    create_or_update_user, update_user_language, get_all_categories,
    get_category_by_id, get_foods_by_category, get_food_by_id,
)
from app.keyboards import (
    get_language_keyboard, get_main_menu_keyboard, get_categories_keyboard,
    get_foods_keyboard, get_food_detail_keyboard, get_contact_keyboard,
)
from app.middlewares.i18n import I18n, I18nMiddleware, setup_i18n

router = Router()

i18n = setup_i18n()
router.message.middleware(I18nMiddleware(i18n))
router.callback_query.middleware(I18nMiddleware(i18n))


@router.message(CommandStart())
async def cmd_start(message: Message, i18n: I18n, locale: str):
    await create_or_update_user(
        telegram_id=message.from_user.id,
        username=message.from_user.username,
        full_name=message.from_user.full_name,
        language=locale
    )
    await message.answer(i18n("welcome", locale), reply_markup=get_language_keyboard())


@router.callback_query(F.data.startswith("lang:"))
async def process_language_selection(callback: CallbackQuery, i18n: I18n):
    lang = callback.data.split(":")[1]
    await update_user_language(callback.from_user.id, lang)
    await callback.message.edit_text(i18n("main_menu", lang), reply_markup=get_main_menu_keyboard(i18n, lang))
    await callback.answer(i18n("language_changed", lang))


@router.callback_query(F.data == "change_lang")
async def process_change_language(callback: CallbackQuery, i18n: I18n, locale: str):
    await callback.message.edit_text(i18n("select_language", locale), reply_markup=get_language_keyboard())
    await callback.answer()


@router.callback_query(F.data == "main_menu")
async def process_main_menu(callback: CallbackQuery, i18n: I18n, locale: str):
    await callback.message.edit_text(i18n("main_menu", locale), reply_markup=get_main_menu_keyboard(i18n, locale))
    await callback.answer()


@router.callback_query(F.data == "menu")
async def process_menu(callback: CallbackQuery, i18n: I18n, locale: str):
    categories = await get_all_categories()
    await callback.message.edit_text(i18n("select_category", locale), reply_markup=get_categories_keyboard(categories, i18n, locale))
    await callback.answer()


@router.callback_query(F.data.startswith("category:"))
async def process_category(callback: CallbackQuery, i18n: I18n, locale: str):
    category_id = int(callback.data.split(":")[1])
    category = await get_category_by_id(category_id)
    if not category:
        await callback.answer("Category not found")
        return
    
    foods = await get_foods_by_category(category_id)
    await callback.message.edit_text(
        i18n("select_food", locale, category=category.get_name(locale)),
        reply_markup=get_foods_keyboard(foods, category_id, i18n, locale)
    )
    await callback.answer()


@router.callback_query(F.data.startswith("food:"))
async def process_food(callback: CallbackQuery, i18n: I18n, locale: str):
    food_id = int(callback.data.split(":")[1])
    food = await get_food_by_id(food_id)
    if not food:
        await callback.answer("Food not found")
        return
    
    description = food.get_description(locale) or i18n("no_description", locale)
    price_formatted = "{:,.0f}".format(food.price).replace(",", " ")
    
    await callback.message.edit_text(
        i18n("food_info", locale, name=food.get_name(locale), description=description, price=price_formatted),
        reply_markup=get_food_detail_keyboard(food.category_id, i18n, locale)
    )
    await callback.answer()


@router.callback_query(F.data == "contact")
async def process_contact(callback: CallbackQuery, i18n: I18n, locale: str):
    await callback.message.edit_text(i18n("contact_info", locale, phone=RESTAURANT_PHONE), reply_markup=get_contact_keyboard(i18n, locale))
    await callback.answer()
