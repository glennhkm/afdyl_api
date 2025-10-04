# Arabic Tashkeel API

[![Python Version](https://img.shields.io/badge/python-3.9%2B-blue.svg)](https://www.python.org/downloads/)
[![Flask Version](https://img.shields.io/badge/flask-3.0.3-green.svg)](https://flask.palletsprojects.com/)
[![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Code style: black](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)

API sederhana untuk menambahkan tashkeel (harakat/diacritics) pada teks Arab menggunakan Flask dan library Mishkal.

## 🌟 Fitur

- ✅ Menambahkan harakat otomatis pada teks Arab
- ✅ RESTful API dengan response JSON
- ✅ CORS enabled untuk integrasi frontend
- ✅ Error handling yang komprehensif
- ✅ Input validation
- ✅ Production-ready
- ✅ Siap deploy ke Vercel

## 📋 Prerequisites

- Python 3.8+
- pip
- Virtual environment (recommended)

## 🚀 Installation

1. Clone repository ini

2. Aktifkan virtual environment:
```bash
source .venv/bin/activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Copy file environment (opsional):
```bash
cp .env.example .env
```

## 🏃 Running Locally

### Development Mode

```bash
python run.py
```

Server akan berjalan di `http://localhost:5000`

### Production Mode (dengan Gunicorn)

```bash
gunicorn "app:create_app()" --bind 0.0.0.0:5000
```

## 📡 API Endpoints

### 1. Root Endpoint

**GET** `/api/`

Response:
```json
{
  "message": "Arabic Tashkeel API",
  "version": "1.0.0",
  "endpoints": {
    "tashkeel": {
      "url": "/api/tashkeel",
      "method": "POST",
      "description": "Add diacritics to Arabic text"
    },
    "health": {
      "url": "/api/health",
      "method": "GET",
      "description": "Check API health status"
    }
  }
}
```

### 2. Health Check

**GET** `/api/health`

Response:
```json
{
  "status": "healthy",
  "service": "Arabic Tashkeel API"
}
```

### 3. Tashkeel (Main Endpoint)

**POST** `/api/tashkeel`

Request Body:
```json
{
  "text": "تطلع الشمس صباحا",
  "strip_harakat": false
}
```

Response Success (200):
```json
{
  "success": true,
  "original_text": "تطلع الشمس صباحا",
  "vocalized_text": "تَطْلُعُ الشَّمْسُ صَبَاحًا",
  "length": 25
}
```

Response Error (400/500):
```json
{
  "success": false,
  "error": "Error message here"
}
```

## 📝 Contoh Penggunaan

### cURL

```bash
curl -X POST http://localhost:5000/api/tashkeel \
  -H "Content-Type: application/json" \
  -d '{"text": "السلام عليكم ورحمة الله وبركاته"}'
```

### Python

```python
import requests

url = "http://localhost:5000/api/tashkeel"
data = {
    "text": "بسم الله الرحمن الرحيم"
}

response = requests.post(url, json=data)
print(response.json())
```

### JavaScript (Fetch)

```javascript
fetch('http://localhost:5000/api/tashkeel', {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
  },
  body: JSON.stringify({
    text: 'الحمد لله رب العالمين'
  })
})
.then(response => response.json())
.then(data => console.log(data));
```

## 🚢 Deployment ke Vercel

1. Install Vercel CLI (jika belum):
```bash
npm i -g vercel
```

2. Login ke Vercel:
```bash
vercel login
```

3. Deploy:
```bash
vercel
```

Untuk production deployment:
```bash
vercel --prod
```

### Konfigurasi Vercel

File `vercel.json` sudah dikonfigurasi dengan:
- Python runtime
- Routing ke Flask app
- Environment variables

## 🏗️ Struktur Proyek

```
Afdyl-API/
├── api/
│   └── index.py              # Entry point untuk Vercel
├── app/
│   ├── __init__.py           # Application factory
│   ├── config.py             # Configuration
│   ├── routes.py             # API routes
│   ├── errors.py             # Error handlers
│   ├── services/
│   │   ├── __init__.py
│   │   └── tashkeel_service.py  # Tashkeel logic
│   └── utils/
│       ├── __init__.py
│       └── validators.py     # Input validation
├── .env.example              # Environment variables template
├── .gitignore
├── requirements.txt          # Python dependencies
├── vercel.json              # Vercel configuration
├── run.py                   # Development server
└── README.md
```

## 🛡️ Security & Best Practices

- ✅ Input validation untuk mencegah injection attacks
- ✅ Rate limiting (dapat ditambahkan dengan Flask-Limiter)
- ✅ CORS configuration
- ✅ Maximum request size (16KB)
- ✅ Error handling yang aman (tidak expose internal errors)
- ✅ Environment variables untuk konfigurasi sensitif

## 🧪 Testing

Project ini sudah dilengkapi dengan unit tests menggunakan pytest.

### Menjalankan Tests

```bash
# Install development dependencies
pip install -r requirements-dev.txt

# Run all tests
pytest

# Run with verbose output
pytest -v

# Run with coverage
pytest --cov=app tests/
```

### Test Coverage

Tests mencakup:
- ✅ Health check endpoint
- ✅ Root API endpoint
- ✅ Successful tashkeel requests
- ✅ Invalid input handling
- ✅ Error cases
- ✅ Content type validation

## 📦 Dependencies

- **Flask**: Web framework
- **mishkal**: Library untuk tashkeel Arab
- **gunicorn**: WSGI HTTP Server untuk production
- **python-dotenv**: Environment variables management
- **flask-cors**: Cross-Origin Resource Sharing

## 🤝 Contributing

Kontribusi sangat diterima! Silakan buat pull request atau issue.

## 📄 License

MIT License

## 👤 Author

Dibuat dengan ❤️ untuk komunitas developer
