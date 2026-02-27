# 🛒 FastMarket API - Gestión de Inventario

API profesional desarrollada con **FastAPI** y **PostgreSQL** para la gestión de inventario de un supermercado.

## 🚀 Características Principales
* **Seguridad Robusta**: Implementación de autenticación **JWT (JSON Web Tokens)** para proteger rutas críticas.
* **Base de Datos**: Integración con PostgreSQL utilizando **SQLAlchemy ORM**.
* **Validación de Datos**: Uso de esquemas de **Pydantic** para asegurar la integridad de la información.
* **Documentación Automática**: Swagger UI integrada para pruebas rápidas de endpoints.

## 🛠️ Tecnologías utilizadas
* Python 3.x
* FastAPI
* PostgreSQL & SQLAlchemy
* Jose (JWT) & Passlib (Bcrypt)

## 🔒 Seguridad
Las rutas de creación (`POST /products/`) están protegidas. Se requiere un **Access Token** obtenido mediante el login para realizar cambios en el inventario.