# La Gabbia - Backend API (Python & FastAPI)

Fine dining İtalyan restoranı **La Gabbia** için geliştirilmiş Python FastAPI + SQLite backend servisi.

## 🚀 Özellikler
- **Masa Rezervasyonları API'si**: `POST /api/reservations`, `GET /api/reservations`, `PATCH /api/reservations/{id}/status`
- **Menü API'si**: `GET /api/menu`
- **İletişim & Restoran Bilgisi**: `GET /api/info`, `POST /api/contact`
- **Otomatik Swagger UI**: `/docs`

## 📦 Kurulum & Çalıştırma
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --host 0.0.0.0 --port 8000
```
