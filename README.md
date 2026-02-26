# 🛒 FastMarket API

Esta es una API profesional desarrollada con **FastAPI** para la gestión de inventarios de un supermercado. El sistema permite realizar operaciones **CRUD** completas y persiste los datos en una base de datos **PostgreSQL**.

## 🚀 Tecnologías Utilizadas
* **Backend:** FastAPI
* **Base de Datos:** PostgreSQL 17
* **ORM:** SQLAlchemy
* **Servidor:** Uvicorn

## ✨ Características
- **Sincronización Automática:** El sistema crea las tablas en la base de datos al iniciar el servidor.
- **Documentación Interactiva:** Incluye Swagger UI para probar los endpoints en tiempo real.
- **Operaciones CRUD:**
  - `GET /`: Verificación de conexión.
  - `POST /products/`: Crear nuevos productos (ej. Manzana Roja).
  - `GET /products/`: Listar inventario completo.

## 🛠️ Instalación y Uso
1. Clonar el repositorio.
2. Crear un entorno virtual: `python -m venv env`.
3. Instalar dependencias: `pip install -r requirements.txt`.
4. Ejecutar la API: `uvicorn main:app --reload`.

---
Desarrollado con ❤️ por Paula.