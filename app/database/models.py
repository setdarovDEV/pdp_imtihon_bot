from sqlalchemy import Column, Integer, String, Float, ForeignKey, BigInteger, Boolean
from sqlalchemy.orm import relationship, declarative_base

Base = declarative_base()


class Category(Base):
    __tablename__ = "categories"
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    name_uz = Column(String(100), nullable=False)
    name_ru = Column(String(100), nullable=False)
    name_en = Column(String(100), nullable=False)
    order = Column(Integer, default=0)
    is_active = Column(Boolean, default=True)
    
    foods = relationship("Food", back_populates="category", lazy="selectin")
    
    def get_name(self, lang: str) -> str:
        names = {"uz": self.name_uz, "ru": self.name_ru, "en": self.name_en}
        return names.get(lang, self.name_uz)


class Food(Base):
    __tablename__ = "foods"
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    name_uz = Column(String(200), nullable=False)
    name_ru = Column(String(200), nullable=False)
    name_en = Column(String(200), nullable=False)
    description_uz = Column(String(500), nullable=True)
    description_ru = Column(String(500), nullable=True)
    description_en = Column(String(500), nullable=True)
    price = Column(Float, nullable=False)
    image_url = Column(String(500), nullable=True)
    category_id = Column(Integer, ForeignKey("categories.id"), nullable=False)
    is_active = Column(Boolean, default=True)
    order = Column(Integer, default=0)
    
    category = relationship("Category", back_populates="foods")
    
    def get_name(self, lang: str) -> str:
        names = {"uz": self.name_uz, "ru": self.name_ru, "en": self.name_en}
        return names.get(lang, self.name_uz)
    
    def get_description(self, lang: str) -> str:
        descriptions = {"uz": self.description_uz, "ru": self.description_ru, "en": self.description_en}
        return descriptions.get(lang, self.description_uz) or ""


class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    telegram_id = Column(BigInteger, unique=True, nullable=False)
    username = Column(String(100), nullable=True)
    full_name = Column(String(200), nullable=True)
    language = Column(String(10), default="uz")
