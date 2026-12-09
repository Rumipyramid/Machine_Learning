# Mu en la web: el mismo servidor del Raspberry Pi (mu-pi/servidor.py), con clave de acceso.
# Se construye desde la raíz del repo:  fly deploy . --config mu-web/fly.toml
FROM python:3.12-slim
WORKDIR /app
COPY . .
# El cerebro se arma al construir la imagen: cada despliegue lleva los nodos y el registro de fuentes del momento.
RUN python3 research/grafo/preguntar/build_corpus.py
ENV MU_DATOS=/data MU_PUERTO=8080 PYTHONUNBUFFERED=1
EXPOSE 8080
CMD ["python3", "mu-pi/servidor.py"]
