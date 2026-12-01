# Python image
FROM python:3.14-slim

# Ishchi papka
WORKDIR /app

# Python sozlamalari
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Dependencies
COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

# Loyiha fayllari
COPY . .

# Botni ishga tushirish
CMD ["python", "app.py"]