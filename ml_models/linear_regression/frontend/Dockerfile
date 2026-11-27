FROM python:3.11-slim

WORKDIR /frontend

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

CMD gunicorn confing.wsi:application ..blind 0.0.0.0:${PORT:-8001}