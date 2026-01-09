import json
from pathlib import Path
from typing import Any

from aiogram import BaseMiddleware
from aiogram.types import TelegramObject, CallbackQuery, Message

from app.database import get_user


class I18n:
    def __init__(self, locales_dir: str, default_locale: str = "uz"):
        self.locales_dir = Path(locales_dir)
        self.default_locale = default_locale
        self.translations: dict[str, dict[str, str]] = {}
        self._load_translations()
    
    def _load_translations(self):
        for locale_dir in self.locales_dir.iterdir():
            if locale_dir.is_dir():
                locale = locale_dir.name
                messages_file = locale_dir / "messages.json"
                if messages_file.exists():
                    with open(messages_file, "r", encoding="utf-8") as f:
                        self.translations[locale] = json.load(f)
    
    def get(self, key: str, locale: str = None, **kwargs) -> str:
        locale = locale or self.default_locale
        
        if locale in self.translations and key in self.translations[locale]:
            text = self.translations[locale][key]
        elif key in self.translations.get(self.default_locale, {}):
            text = self.translations[self.default_locale][key]
        else:
            return key
        
        if kwargs:
            try:
                text = text.format(**kwargs)
            except KeyError:
                pass
        return text
    
    def __call__(self, key: str, locale: str = None, **kwargs) -> str:
        return self.get(key, locale, **kwargs)


class I18nMiddleware(BaseMiddleware):
    def __init__(self, i18n: I18n):
        self.i18n = i18n
        super().__init__()
    
    async def __call__(self, handler, event: TelegramObject, data: dict[str, Any]):
        user_id = None
        
        if isinstance(event, Message) and event.from_user:
            user_id = event.from_user.id
        elif isinstance(event, CallbackQuery) and event.from_user:
            user_id = event.from_user.id
        
        locale = self.i18n.default_locale
        
        if user_id:
            user = await get_user(user_id)
            if user and user.language:
                locale = user.language
        
        data["i18n"] = self.i18n
        data["locale"] = locale
        data["_"] = lambda key, **kwargs: self.i18n.get(key, locale, **kwargs)
        
        return await handler(event, data)


def setup_i18n() -> I18n:
    locales_dir = Path(__file__).parent.parent.parent / "locales"
    return I18n(str(locales_dir))
