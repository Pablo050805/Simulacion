# simulacion/Dockerfile
FROM python:3.10-slim

# Instalamos dependencias del sistema
RUN apt-get update && apt-get install -y \
    build-essential \
    libssl-dev \
    libffi-dev \
    python3-dev \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# 1. Copiamos los requirements desde la carpeta hermana (relativo al contexto de build)
COPY alpha_mark_protocol/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 2. Copiamos TODO el código fuente original dentro del contenedor
COPY alpha_mark_protocol/ .

# 3. Copiamos el script de entrada de la simulación
COPY simulacion/entrypoint.sh /usr/local/bin/
RUN chmod +x /usr/local/bin/entrypoint.sh

# Puertos (P2P y API)
EXPOSE 9333 8080

ENTRYPOINT ["entrypoint.sh"]