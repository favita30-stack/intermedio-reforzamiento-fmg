# app-cinema-fmg
# Cinema App - Sistema de Gestión de Cine

Proyecto desarrollado en Django y PostgreSQL para el Reforzamiento N.º 01 (Módulo II - Nivel Intermedio, CERSEU FISI UNMSM).

## Requisitos previos
- Python 3.12+
- PostgreSQL 16+

## Instalación y ejecución
1. Clonar el repositorio:
   `git clone https://github.com/favita30-stack/intermedio-reforzamiento-fmg.git`
2. Crear y activar el entorno virtual:
   `python -m venv venv_faviola_maguina`
   `.\venv_faviola_maguina\Scripts\Activate.ps1`
3. Instalar dependencias:
   `pip install -r requirements.txt`
4. Configurar las credenciales de PostgreSQL en `cinema/settings.py` (base de datos `db_cinema_app_fmg`) y ejecutar migraciones:
   `python manage.py migrate`
5. Iniciar el servidor:
   `python manage.py runserver`
