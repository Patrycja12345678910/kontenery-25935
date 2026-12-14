#instalacja zależności
FROM python:3.11-slim AS builder

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir --prefix=/install -r requirements.txt

#uruchomienie aplikacji
FROM python:3.11-slim

WORKDIR /app

COPY --from=builder /install /usr/local
COPY --chown=10001:10001 app.py .

USER 10001:10001

EXPOSE 5000

HEALTHCHECK --interval=30s --timeout=5s --start-period=10s \
    CMD ["python", "-c", "import urllib.request; urllib.request.urlopen('http://localhost:5000/health')"]

CMD ["python", "app.py"]