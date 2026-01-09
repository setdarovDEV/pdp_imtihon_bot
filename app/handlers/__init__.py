from aiogram import Router
from app.handlers.main import router as main_router_module

main_router = Router()
main_router.include_router(main_router_module)

__all__ = ["main_router"]
