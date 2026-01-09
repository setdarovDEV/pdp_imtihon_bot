import logging
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from sqlalchemy import select

from app.config import DATABASE_URL
from app.database.models import Base, Category, Food, User

logger = logging.getLogger(__name__)

ASYNC_DATABASE_URL = DATABASE_URL.replace("postgresql://", "postgresql+asyncpg://")

engine = create_async_engine(ASYNC_DATABASE_URL, echo=False)
async_session = async_sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)


async def init_db():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    await seed_data()


async def close_db():
    await engine.dispose()


async def seed_data():
    async with async_session() as session:
        result = await session.execute(select(Category))
        if result.scalars().first():
            logger.info("Database already has data, skipping seed")
            return
        
        logger.info("Seeding initial data...")
        
        categories = [
            Category(name_uz="🥗 Salatlar", name_ru="🥗 Салаты", name_en="🥗 Salads", order=1),
            Category(name_uz="🍔 Fast Food", name_ru="🍔 Фаст Фуд", name_en="🍔 Fast Food", order=2),
            Category(name_uz="🍲 Issiq taomlar", name_ru="🍲 Горячие блюда", name_en="🍲 Hot Dishes", order=3),
            Category(name_uz="🍕 Pizza", name_ru="🍕 Пицца", name_en="🍕 Pizza", order=4),
            Category(name_uz="🥤 Ichimliklar", name_ru="🥤 Напитки", name_en="🥤 Drinks", order=5),
            Category(name_uz="🍰 Shirinliklar", name_ru="🍰 Десерты", name_en="🍰 Desserts", order=6),
        ]
        
        session.add_all(categories)
        await session.commit()
        
        for cat in categories:
            await session.refresh(cat)
        
        foods = [
            Food(name_uz="Sezar salat", name_ru="Салат Цезарь", name_en="Caesar Salad",
                 description_uz="Tovuq go'shti, salat barglari, parmezan",
                 description_ru="Куриная грудка, листья салата, пармезан",
                 description_en="Chicken breast, lettuce, parmesan",
                 price=45000, category_id=categories[0].id),
            Food(name_uz="Grek salati", name_ru="Греческий салат", name_en="Greek Salad",
                 description_uz="Pomidor, bodring, feta pishloq, zaytun",
                 description_ru="Помидоры, огурцы, сыр фета, оливки",
                 description_en="Tomatoes, cucumbers, feta cheese, olives",
                 price=38000, category_id=categories[0].id),
            Food(name_uz="Olivier salati", name_ru="Салат Оливье", name_en="Olivier Salad",
                 description_uz="An'anaviy rus salati",
                 description_ru="Традиционный русский салат",
                 description_en="Traditional Russian salad",
                 price=32000, category_id=categories[0].id),
            
            Food(name_uz="Klassik Burger", name_ru="Классический Бургер", name_en="Classic Burger",
                 description_uz="Mol go'shti, salat, pomidor, pishloq",
                 description_ru="Говядина, салат, помидор, сыр",
                 description_en="Beef patty, lettuce, tomato, cheese",
                 price=42000, category_id=categories[1].id),
            Food(name_uz="Double Cheeseburger", name_ru="Двойной Чизбургер", name_en="Double Cheeseburger",
                 description_uz="Ikki qavat go'sht va pishloq",
                 description_ru="Два слоя мяса и сыра",
                 description_en="Two layers of meat and cheese",
                 price=58000, category_id=categories[1].id),
            Food(name_uz="Tovuqli Lavash", name_ru="Куриная Лаваш", name_en="Chicken Wrap",
                 description_uz="Tovuq, sabzavotlar, sous",
                 description_ru="Курица, овощи, соус",
                 description_en="Chicken, vegetables, sauce",
                 price=35000, category_id=categories[1].id),
            Food(name_uz="Hot Dog", name_ru="Хот Дог", name_en="Hot Dog",
                 description_uz="Klassik hot dog sosiska bilan",
                 description_ru="Классический хот дог с сосиской",
                 description_en="Classic hot dog with sausage",
                 price=25000, category_id=categories[1].id),
            
            Food(name_uz="Osh (Palov)", name_ru="Плов", name_en="Pilaf",
                 description_uz="An'anaviy O'zbek oshi",
                 description_ru="Традиционный узбекский плов",
                 description_en="Traditional Uzbek pilaf",
                 price=45000, category_id=categories[2].id),
            Food(name_uz="Lag'mon", name_ru="Лагман", name_en="Lagman",
                 description_uz="Qo'lda cho'zilgan lag'mon",
                 description_ru="Лапша ручной работы",
                 description_en="Hand-pulled noodles",
                 price=38000, category_id=categories[2].id),
            Food(name_uz="Manti", name_ru="Манты", name_en="Manti",
                 description_uz="5 dona, mol go'shti bilan",
                 description_ru="5 штук, с говядиной",
                 description_en="5 pieces, with beef",
                 price=40000, category_id=categories[2].id),
            Food(name_uz="Shashlik", name_ru="Шашлык", name_en="Shashlik",
                 description_uz="Mol go'shti, 200g",
                 description_ru="Говядина, 200г",
                 description_en="Beef, 200g",
                 price=55000, category_id=categories[2].id),
            
            Food(name_uz="Margarita", name_ru="Маргарита", name_en="Margherita",
                 description_uz="Pomidor sousi, motsarella",
                 description_ru="Томатный соус, моцарелла",
                 description_en="Tomato sauce, mozzarella",
                 price=55000, category_id=categories[3].id),
            Food(name_uz="Pepperoni", name_ru="Пепперони", name_en="Pepperoni",
                 description_uz="Pepperoni kolbasa, pishloq",
                 description_ru="Колбаса пепперони, сыр",
                 description_en="Pepperoni sausage, cheese",
                 price=65000, category_id=categories[3].id),
            Food(name_uz="4 Pishloqli", name_ru="4 сыра", name_en="Four Cheese",
                 description_uz="4 xil pishloq",
                 description_ru="4 вида сыра",
                 description_en="4 types of cheese",
                 price=70000, category_id=categories[3].id),
            
            Food(name_uz="Coca-Cola 0.5L", name_ru="Кока-Кола 0.5Л", name_en="Coca-Cola 0.5L",
                 description_uz="Sovuq ichimlik",
                 description_ru="Холодный напиток",
                 description_en="Cold drink",
                 price=12000, category_id=categories[4].id),
            Food(name_uz="Fanta 0.5L", name_ru="Фанта 0.5Л", name_en="Fanta 0.5L",
                 description_uz="Apelsinli ichimlik",
                 description_ru="Апельсиновый напиток",
                 description_en="Orange drink",
                 price=12000, category_id=categories[4].id),
            Food(name_uz="Kompot", name_ru="Компот", name_en="Compote",
                 description_uz="Uy kompoti",
                 description_ru="Домашний компот",
                 description_en="Homemade compote",
                 price=8000, category_id=categories[4].id),
            Food(name_uz="Choy", name_ru="Чай", name_en="Tea",
                 description_uz="Ko'k yoki qora choy",
                 description_ru="Зеленый или черный чай",
                 description_en="Green or black tea",
                 price=10000, category_id=categories[4].id),
            
            Food(name_uz="Tiramisu", name_ru="Тирамису", name_en="Tiramisu",
                 description_uz="Italyan shirinligi",
                 description_ru="Итальянский десерт",
                 description_en="Italian dessert",
                 price=35000, category_id=categories[5].id),
            Food(name_uz="Chak-chak", name_ru="Чак-чак", name_en="Chak-chak",
                 description_uz="An'anaviy shirinlik",
                 description_ru="Традиционная сладость",
                 description_en="Traditional sweet",
                 price=25000, category_id=categories[5].id),
            Food(name_uz="Shokoladli tort", name_ru="Шоколадный торт", name_en="Chocolate Cake",
                 description_uz="Bir bo'lak",
                 description_ru="Один кусок",
                 description_en="One slice",
                 price=30000, category_id=categories[5].id),
        ]
        
        session.add_all(foods)
        await session.commit()
        logger.info(f"Seeded {len(categories)} categories and {len(foods)} foods")


async def get_user(telegram_id: int) -> User | None:
    async with async_session() as session:
        result = await session.execute(select(User).where(User.telegram_id == telegram_id))
        return result.scalars().first()


async def create_or_update_user(telegram_id: int, username: str = None, 
                                full_name: str = None, language: str = "uz") -> User:
    async with async_session() as session:
        result = await session.execute(select(User).where(User.telegram_id == telegram_id))
        user = result.scalars().first()
        
        if user:
            user.username = username
            user.full_name = full_name
            user.language = language
        else:
            user = User(telegram_id=telegram_id, username=username, full_name=full_name, language=language)
            session.add(user)
        
        await session.commit()
        await session.refresh(user)
        return user


async def update_user_language(telegram_id: int, language: str) -> User | None:
    async with async_session() as session:
        result = await session.execute(select(User).where(User.telegram_id == telegram_id))
        user = result.scalars().first()
        
        if user:
            user.language = language
            await session.commit()
            await session.refresh(user)
        return user


async def get_all_categories() -> list[Category]:
    async with async_session() as session:
        result = await session.execute(
            select(Category).where(Category.is_active == True).order_by(Category.order)
        )
        return result.scalars().all()


async def get_category_by_id(category_id: int) -> Category | None:
    async with async_session() as session:
        result = await session.execute(select(Category).where(Category.id == category_id))
        return result.scalars().first()


async def get_foods_by_category(category_id: int) -> list[Food]:
    async with async_session() as session:
        result = await session.execute(
            select(Food).where(Food.category_id == category_id, Food.is_active == True).order_by(Food.order, Food.id)
        )
        return result.scalars().all()


async def get_food_by_id(food_id: int) -> Food | None:
    async with async_session() as session:
        result = await session.execute(select(Food).where(Food.id == food_id))
        return result.scalars().first()
