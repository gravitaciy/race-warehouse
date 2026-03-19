# Используем официальный образ Python 3.11
FROM python:3.12-slim

# Устанавливаем рабочую директорию внутри контейнера
WORKDIR /app

# Обновить pip/setuptools/wheel перед установкой зависимостей Python
RUN pip install --upgrade pip setuptools wheel

# Копируем зависимости
COPY requirements.txt .

# Устанавливаем зависимости
RUN pip install --no-cache-dir -r requirements.txt

# Копируем исходный код приложения
COPY app ./app
COPY alembic ./alembic
COPY alembic.ini .

# Копируем start-скрипт
COPY start.sh .

# Указываем порт, который будет использовать приложение
EXPOSE 8000

# Запуск через start-скрипт (миграции + uvicorn)
CMD ["sh", "./start.sh"]