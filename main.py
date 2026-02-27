from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from database import engine, Base, get_db
import models
import utils
from fastapi.security import OAuth2PasswordBearer
from jose import JWTError, jwt
import schemas
import crud
# Esto le dice a Swagger que busque un token en el botón "Authorize"
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")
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
@app.post("/users/")
def create_user(email: str, password: str, db: Session = Depends(get_db)):
    # 1. Encriptamos la contraseña antes de guardarla
    hashed_password = utils.get_password_hash(password)
    
    # 2. Creamos el objeto usuario (basado en tu modelo de la imagen 546959.png)
    new_user = models.User(email=email, hashed_password=hashed_password)
    
    # 3. Guardamos en PostgreSQL
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    
    return {"mensaje": "Usuario creado con seguridad", "email": new_user.email}
@app.post("/users/")
def create_user(email: str, password: str, db: Session = Depends(get_db)):
    # 1. Encriptamos la contraseña antes de guardarla
    hashed_password = utils.get_password_hash(password)
    
    # 2. Creamos el objeto usuario (basado en tu modelo de la imagen 546959.png)
    new_user = models.User(email=email, hashed_password=hashed_password)
    
    # 3. Guardamos en PostgreSQL
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    
    return {"mensaje": "Usuario creado con seguridad", "email": new_user.email}
@app.post("/login")
def login(email: str, password: str, db: Session = Depends(get_db)):
    # 1. Buscamos al usuario por su email
    user = db.query(models.User).filter(models.User.email == email).first()
    
    # 2. Si no existe o la contraseña no coincide, lanzamos error
    if not user or not utils.verify_password(password, user.hashed_password):
        return {"error": "Credenciales incorrectas"}

    # 3. Si todo está bien, generamos su Token JWT
    access_token = utils.create_access_token(data={"sub": user.email})
    
    return {"access_token": access_token, "token_type": "bearer"}
def get_current_user(token: str = Depends(oauth2_scheme)):
    try:
        # Decodificamos el token usando tu SECRET_KEY de utils.py
        payload = jwt.decode(token, utils.SECRET_KEY, algorithms=[utils.ALGORITHM])
        email: str = payload.get("sub")
        if email is None:
            raise HTTPException(status_code=401, detail="Token inválido")
        return email
    except JWTError:
        raise HTTPException(status_code=401, detail="No se pudo validar la identidad")
    
@app.post("/products/", response_model=schemas.Product)
def create_product(product: schemas.ProductCreate, db: Session = Depends(get_db), current_user: str = Depends(get_current_user)):
    """
    Esta ruta está blindada. Si no hay token, FastAPI lanzará 401 automáticamente.
    """
    return crud.create_product(db=db, product=product)