"""Punto de entrada para un servidor de producción, por ejemplo: gunicorn wsgi:app"""

from red_solidaria import create_app

app = create_app()
