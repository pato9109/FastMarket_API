from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from database import engine, Base, get_db
import models

# 1. Creamos las tablas al iniciar (esto ya lo tenías, ¡perfecto!)
Base.metadata.create_all(bind=engine)

app = FastAPI(title="FastMarket API")

# 2. RUTA PARA VER EL ESTADO (La que ya probaste)
@app.get("/")
def read_root():
    return {"status": "Conectado", "message": "¡API y Base de Datos sincronizadas!"}

# 3. RUTA PARA CREAR UN PRODUCTO (¡Esta es la nueva!)
@app.post("/products/")
def create_product(name: str, price: float, stock: int, db: Session = Depends(get_db)):
    # Creamos el objeto basado en tu modelo
    nuevo_producto = models.Product(name=name, price=price, stock=stock)
    
    # Lo guardamos en la base de datos
    db.add(nuevo_producto)
    db.commit()
    db.refresh(nuevo_producto)
    
    return {"mensaje": "¡Producto creado con éxito!", "producto": nuevo_producto}

# 4. RUTA PARA VER TODOS LOS PRODUCTOS
@app.get("/products/")
def get_products(db: Session = Depends(get_db)):
    productos = db.query(models.Product).all()
    return productos
# RUTA PARA BORRAR UN PRODUCTO POR SU ID
@app.delete("/products/{product_id}")
def delete_product(product_id: int, db: Session = Depends(get_db)):
    # Buscamos el producto en la base de datos
    db_product = db.query(models.Product).filter(models.Product.id == product_id).first()
    
    # Si no existe, lanzamos un error 404
    if db_product is None:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    
    # Si existe, lo borramos
    db.delete(db_product)
    db.commit()
    
    return {"mensaje": f"Producto con ID {product_id} eliminado correctamente"}