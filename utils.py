from passlib.context import CryptContext
from datetime import datetime, timedelta
from jose import jwt

# Configuramos el algoritmo de cifrado (bcrypt es el más seguro hoy)
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# Función para convertir contraseña en código secreto (Hash)
def get_password_hash(password):
    return pwd_context.hash(password)

# Función para verificar si la contraseña coincide con el código secreto
def verify_password(plain_password, hashed_password):
    return pwd_context.verify(plain_password, hashed_password)
# Estas son tus configuraciones de seguridad profesional
SECRET_KEY = "tu_llave_secreta_super_segura" # ¡Cámbiala luego!
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

def create_access_token(data: dict):
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt