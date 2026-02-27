from sqlalchemy import Column, Integer, String, Float, Boolean
from database import Base

# 1. Mantenemos la clase de productos que ya funciona
class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    price = Column(Float, nullable=False)
    stock = Column(Integer, default=0)

# 2. AÑADIMOS la nueva clase de usuarios debajo
class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False) # Guardaremos la clave encriptada
    is_active = Column(Boolean, default=True)
    