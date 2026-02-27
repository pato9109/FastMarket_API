from pydantic import BaseModel

# Lo que pides para crear un producto
class ProductBase(BaseModel):
    name: str
    price: float
    stock: int

class ProductCreate(ProductBase):
    pass

# Cómo se ve el producto cuando sale de la base de datos
class Product(ProductBase):
    id: int

    class Config:
        from_attributes = True