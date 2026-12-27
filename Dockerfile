FROM python:3.13-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt gunicorn==23.0.0
COPY red_solidaria red_solidaria
COPY wsgi.py .
ENV RED_SOLIDARIA_BD=/datos/red_solidaria.sqlite \
    RED_SOLIDARIA_HTTPS=1
VOLUME /datos
EXPOSE 8000
# Una sola instancia: SQLite no se comparte bien entre varios servidores.
CMD ["gunicorn", "--bind", "0.0.0.0:8000", "--workers", "2", "wsgi:app"]
