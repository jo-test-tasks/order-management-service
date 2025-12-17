# 🍽️ Система Бронювання Столиків

Реалізація тестового завдання: Django JSON API для бронювання столиків з фокусом на конкурентну безпеку та цілісність даних.

---

## 🚀 Запуск

```bash
make build    # збір Docker-образів
make up       # запуск контейнерів
make migrate  # застосування міграцій
```

API доступне за адресою `http://127.0.0.1:8000`  
Основні endpoint’и:
- `GET /api/tables/available/`
- `POST /api/bookings/`
---

## 🧪 Тести

```bash
make test
---

# 🔌 API Documentation (PowerShell Friendly)

> Коротка та чітка документація API з прикладами запитів.
> Приклади запитів наведено у форматі PowerShell (Invoke-RestMethod), оскільки проєкт тестувався в середовищі Windows.
> Логіка та структура запитів повністю відповідають curl-еквівалентам.

**Base URL:** `http://127.0.0.1:8000`  
**Формат дати:** `DD.MM.YYYYTHH:MM` (наприклад `18.12.2025T14:00`)

---

## ### GET `/api/tables/available/`
**Отримати доступні столики**

Повертає список столиків, які **не мають бронювання** у вікні **±2 години** від заданого часу.  
Якщо параметр `date` не передано — повертає всі столики.

### Query params
- `date` *(optional)* — `DD.MM.YYYYTHH:MM`

### Запит
```powershell
Invoke-RestMethod "http://127.0.0.1:8000/api/tables/available/" |
  ConvertTo-Json -Depth 10
```

### Відповідь · `200 OK`
```json
{
  "tables": [
    { "id": 1, "name": "Table 1" },
    { "id": 2, "name": "Table 2" }
  ]
}
```

---

## ### GET `/api/tables/available/?date=…`
**Перевірка доступності на конкретну дату**

Повертає лише столики, **вільні у вікні ±2 години**.

### Запит
```powershell
$dt = (Get-Date).AddDays(1).ToString("dd.MM.yyyy'T'HH:mm")
Invoke-RestMethod ("http://127.0.0.1:8000/api/tables/available/?date=" + $dt) |
  ConvertTo-Json -Depth 10
```

### Відповідь · `200 OK`
```json
{
  "tables": [
    { "id": 2, "name": "Table 2" }
  ]
}
```

---

## ### POST `/api/bookings/`
**Створює бронювання** (повертає `201 Created`)

> Рекомендований сценарій:  
> **перевірити доступність → обрати перший доступний столик → створити бронювання**

### Body (JSON)
```json
{
  "table": 1,
  "date": "18.12.2025T14:00",
  "client_name": "Alex",
  "client_phone": "0931234567"
}
```

### Запит
```powershell
$base = (Get-Date).AddDays(1)

for ($i=0; $i -lt 24; $i++) {
  $dt = $base.AddMinutes(30*$i).ToString("dd.MM.yyyy'T'HH:mm")
  $available = Invoke-RestMethod ("http://127.0.0.1:8000/api/tables/available/?date=" + $dt)

  if ($available.tables -and $available.tables.Count -gt 0) {
    Write-Host "✅ Found slot: $dt (table id = $($available.tables[0].id))"

    $body = @{
      table        = $available.tables[0].id
      date         = $dt
      client_name  = "Alex"
      client_phone = "0931234567"
    } | ConvertTo-Json

    Invoke-RestMethod "http://127.0.0.1:8000/api/bookings/" `
      -Method Post `
      -ContentType "application/json" `
      -Body $body | ConvertTo-Json -Depth 10

    break
  }
}

if (-not $available.tables -or $available.tables.Count -eq 0) {
  Write-Host "❌ No available tables found in next 12 hours window"
}
```

### Відповідь · `201 Created`
```json
{
  "id": 10,
  "table": { "id": 2, "name": "Table 2" },
  "date": "2025-12-18T14:00:00",
  "client_name": "Alex",
  "client_phone": "0931234567",
  "created_at": "2025-12-17T19:45:12.123456"
}
```

---

## ❌ Можливі помилки

### `400 Bad Request` — конфлікт часу
```json
{
  "detail": "Table is already booked during this time (±2 hours overlap)."
}
```

### `400 Bad Request` — дата в минулому
```json
{
  "detail": "Booking date cannot be in the past."
}
```

### `400 Bad Request` — невірний формат дати
```json
{
  "detail": "Datetime has wrong format. Use one of these formats instead: DD.MM.YYYYTHH:MM."
}
```

---

## 🛡️ Архітектурні рішення

| Проблема | Рішення | Чому |
|--------|--------|-----|
| Гонки (Race conditions) | `select_for_update` | Запобігає подвійним бронюванням при одночасних запитах |
| Перекриття часу | Вікно `±2 години` | Реалістична тривалість відвідування та часовий буфер |
| Цілісність даних | Обмеження БД | Остання лінія захисту (база даних відхиляє дублікати) |

---

## 🧰 Makefile команди

```bash
make build    # build docker images
make up       # start app
make down     # stop app
make logs     # follow logs (web)
make shell    # enter web container
make migrate  # run migrations
make test     # run tests
make lint     # flake8
make format   # black
```
