from sqlalchemy.orm import Session
import models, schemas

def create_product(db: Session, product: schemas.ProductCreate):
    # Creamos el objeto basado en tu modelo de base de datos
    db_product = models.Product(
        name=product.name, 
        price=product.price, 
        stock=product.stock
    )
    db.add(db_product) # Lo preparamos
    db.commit()        # Lo guardamos en PostgreSQL
    db.refresh(db_product) # Traemos el ID generado
    return db_product