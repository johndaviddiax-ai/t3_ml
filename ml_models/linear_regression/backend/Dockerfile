FROM python:3.10-slim

WORKDIR /backend

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

#Entrena y genera el artefacto en build
RUN python train.py

EXPOSE 8000