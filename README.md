## Race Warehouse

Веб-приложение для учёта товаров на складах: CRUD товаров/складов и операции с остатками (receipt/shipment/transfer) + журнал движений.  
Стек: **FastAPI (Python) + PostgreSQL (async SQLAlchemy) + Alembic миграции** и **frontend на Vue/Vite**.

API доступно под префиксом `'/api'` (например, `/api/products`, `/api/warehouses`), документация FastAPI — по адресу `/docs`.

---

## Быстрый старт через Docker (Compose)

Предварительно: установлен **Docker** и Docker Compose.

1. Создайте внешний Docker-сеть (если её ещё нет):
```powershell
docker network create rw_network
```

2. Подготовьте env-файлы (можно использовать значения “как в примерах”, ничего не придумывая):
```powershell
Copy-Item .env.example .env
Copy-Item backend\.env.example backend\.env
Copy-Item frontend\.env.example frontend\.env
```

- Для БД можно не менять параметры в `.env` (там уже дефолты).
- Чтобы фронтенд в **Docker production** смог достучаться до API, в корневом `.env` добавьте/переопределите:
  - `VITE_API_BASE_URL=http://localhost:8000`
  - (остальное можно оставить по умолчанию)

3. Запустите:
```powershell
docker compose up --build -d
```

4. Миграции применяются **автоматически** при старте контейнера `race-warehouse-backend` (таблицы и схема приводятся к актуальному состоянию).

5. Откройте фронтенд:
- `http://localhost:5000`

---

## Опциональная настройка через `.env`

Используются следующие файлы:

- Корневой `.env`
  - `POSTGRES_USER`, `POSTGRES_PASSWORD`, `POSTGRES_DB` (для контейнера Postgres)
  - `VITE_API_BASE_URL` (используется на этапе сборки фронтенда в Docker)
- `backend/.env`
  - `DATABASE_URL`, `APP_TITLE`, `APP_VERSION`, `DEBUG`
- `frontend/.env`
  - `VITE_API_BASE_URL` (актуально в dev)

---

## Запуск в dev-режиме без Docker

### 1) PostgreSQL локально
Поднимите PostgreSQL локально и создайте БД `race_warehouse` (или настройте `DATABASE_URL` под себя):
- `postgres` / `postgres` по умолчанию (как в примерах).

### 2) Backend (FastAPI)
```powershell
cd backend
python -m venv .venv
. .venv\Scripts\Activate
pip install -r requirements.txt

# настройте DATABASE_URL (лучше через backend/.env или переменную окружения)
alembic upgrade head

uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```
Открыть API-доки: `http://localhost:8000/docs`

### 3) Frontend (Vite)
```powershell
cd frontend
npm ci
npm run dev
```
Открыть: `http://localhost:5173` (или порт, который покажет Vite).  
В dev фронт ходит на API напрямую через `frontend/.env` (см. `VITE_API_BASE_URL`).

---