# backend-fastapi

Procedimiento para compañeros que descarguen el backend:

Clonar el repo:
git clone <repo-url>
cd backend-fastapi

Crear un entorno virtual:
python -m venv venv
source venv/bin/activate

Instalar dependencias:
pip install -r requirements.txt

Crear su .env con sus propias credenciales PostgreSQL.
Crear la base de datos y usuario en PostgreSQL (si no existe).
Ejecutar creación de tablas:
python -c "from app.core.init_db import create_tables; create_tables()"

Levantar servidor:
uvicorn app.main:app --reload