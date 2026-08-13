# Crypto API 🚀

**Crypto API** — это высокопроизводительный RESTful сервис на **FastAPI** для получения данных с криптовалютной биржи Binance. Реализован с соблюдением принципов **SOLID** и чистой архитектуры.

---

## 📦 Стек технологий

| Категория | Технологии |
|-----------|------------|
| **Язык** | Python 3.12+ |
| **Фреймворк** | FastAPI |
| **HTTP-клиент** | HTTPX (асинхронный) |
| **Валидация** | Pydantic v2 |
| **Сервер** | Uvicorn |
| **Архитектура** | SOLID, Clean Architecture, Dependency Injection |

---

## ⚡ Быстрый старт

### 1️⃣ Клонирование репозитория
```bash
git clone https://github.com/your-username/crypto_api.git
cd crypto_api
2️⃣ Создание виртуального окружения
bash
python3 -m venv venv
source venv/bin/activate   # Linux/Mac
# или
venv\Scripts\activate      # Windows
3️⃣ Установка зависимостей
bash
pip install -r requirements.txt
4️⃣ Запуск сервера
bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
Сервер будет доступен по адресу: http://localhost:8000

📚 Документация API
После запуска доступна интерактивная документация:

Swagger UI: http://localhost:8000/docs

ReDoc: http://localhost:8000/redoc

📋 Эндпоинты
1. Получить цену монеты
http
GET /api/v1/price/{symbol}
Пример:

bash
curl http://localhost:8000/api/v1/price/BTCUSDT
Ответ:

json
{
  "success": true,
  "data": {
    "symbol": "BTCUSDT",
    "price": "45000.00",
    "timestamp": "2026-08-13T12:00:00"
  },
  "error": null
}
2. Получить цены нескольких монет
http
GET /api/v1/prices?symbols={symbol1},{symbol2},...
Пример:

bash
curl "http://localhost:8000/api/v1/prices?symbols=BTCUSDT,ETHUSDT,SOLUSDT"
Ответ:

json
{
  "success": true,
  "data": [
    {
      "symbol": "BTCUSDT",
      "price": "45000.00",
      "timestamp": "2026-08-13T12:00:00"
    },
    {
      "symbol": "ETHUSDT",
      "price": "3200.00",
      "timestamp": "2026-08-13T12:00:00"
    }
  ],
  "error": null
}
3. Получить 24-часовую статистику
http
GET /api/v1/ticker/{symbol}
Пример:

bash
curl http://localhost:8000/api/v1/ticker/BTCUSDT
Ответ:

json
{
  "success": true,
  "data": {
    "symbol": "BTCUSDT",
    "price": "45000.00",
    "volume": "12345.67",
    "high_24h": "46000.00",
    "low_24h": "44000.00",
    "change_24h": "2.5",
    "timestamp": "2026-08-13T12:00:00"
  },
  "error": null
}
4. Получить свечи (K-Line)
http
GET /api/v1/klines/{symbol}?interval={interval}&limit={limit}
Параметры:

Параметр	Описание	Значения	По умолчанию
interval	Интервал свечи	1m, 5m, 15m, 30m, 1h, 2h, 4h, 6h, 8h, 12h, 1d, 3d, 1w, 1M	1h
limit	Количество свечей	1 – 1000	100
Пример:

bash
curl "http://localhost:8000/api/v1/klines/BTCUSDT?interval=1h&limit=10"
5. Получить последние сделки
http
GET /api/v1/trades/{symbol}?limit={limit}
Параметры:

Параметр	Описание	По умолчанию
limit	Количество сделок	100
Пример:

bash
curl "http://localhost:8000/api/v1/trades/BTCUSDT?limit=5"
6. Health Check
http
GET /health
Пример:

bash
curl http://localhost:8000/health
Ответ:

json
{
  "status": "ok",
  "version": "1.0.0"
}
# Получить цену BTC
curl http://localhost:8000/api/v1/price/BTCUSDT

# Получить цены нескольких монет
curl "http://localhost:8000/api/v1/prices?symbols=BTCUSDT,ETHUSDT,SOLUSDT"

# Получить 24h статистику
curl http://localhost:8000/api/v1/ticker/BTCUSDT

# Получить свечи
curl "http://localhost:8000/api/v1/klines/BTCUSDT?interval=1h&limit=10"

# Получить сделки
curl "http://localhost:8000/api/v1/trades/BTCUSDT?limit=5"

# Health check
curl http://localhost:8000/health
🤝 Вклад в проект
Fork репозитория

Создайте ветку (git checkout -b feature/amazing-feature)

Закоммитьте изменения (git commit -m 'Add some amazing feature')

Запушьте (git push origin feature/amazing-feature)

Откройте Pull Request

