# 🪙 Aplikasi Prediksi Harga Silver Real-Time

Aplikasi web untuk analisis dan prediksi harga silver menggunakan data real-time dari goldapi.io dengan visualisasi chart interaktif.

![Silver Price Tracker](https://img.shields.io/badge/Silver-Price%20Tracker-blue)
![Python](https://img.shields.io/badge/Python-3.8+-green)
![Flask](https://img.shields.io/badge/Flask-3.0-lightgrey)

## 🚀 Fitur

✅ **Data Real-Time** - Harga silver langsung dari goldapi.io API  
✅ **Chart Interaktif** - Visualisasi 60 hari historis dengan Chart.js  
✅ **Dual Currency** - Tampilan dalam IDR/gram dan USD/oz  
✅ **Prediksi 7 Hari** - Prediksi harga menggunakan moving average  
✅ **Statistik Lengkap** - Tertinggi, terendah, rata-rata, volatilitas  
✅ **Auto-Refresh** - Update otomatis setiap 30 detik  

## 🛠️ Teknologi

**Backend:**
- Flask (Python web framework)
- Pandas & NumPy (Data processing)
- Requests (API calls)
- goldapi.io API (Real-time silver prices)

**Frontend:**
- HTML5, CSS3, JavaScript
- Chart.js (Interactive charts)
- Responsive design

## 📋 Prasyarat

- Python 3.8 atau lebih tinggi
- pip (Python package manager)
- API Key dari [goldapi.io](https://www.goldapi.io) (gratis 1000 request/bulan)

## 🔧 Instalasi

### 1. Clone Repository

```bash
git clone https://github.com/username/silver-price-predictor.git
cd silver-price-predictor
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Setup API Key

Buka file `backend/app.py` dan ganti API key di baris 12:

```python
GOLDAPI_KEY = 'your-goldapi-key-here'
```

Atau buat file `.env` di folder `backend/`:

```
GOLDAPI_KEY=your-goldapi-key-here
```

## 🚀 Cara Menjalankan

### 1. Jalankan Backend

```bash
cd backend
python app.py
```

Server akan berjalan di `http://127.0.0.1:5000`

### 2. Buka Frontend

Buka file `frontend/index.html` di browser (double-click atau drag ke browser).

Aplikasi akan langsung menampilkan data harga silver real-time!

## 📊 API Endpoints

- `GET /api/health` - Cek status server
- `GET /api/silver/current` - Harga silver saat ini
- `GET /api/silver/historical?days=60` - Data historis
- `GET /api/silver/predict` - Prediksi 7 hari ke depan
- `GET /api/silver/stats` - Statistik harga

## 📸 Screenshot

### Dashboard Utama
Menampilkan harga real-time, chart 60 hari, dan statistik lengkap.

### Prediksi 7 Hari
Prediksi harga silver untuk 7 hari ke depan berdasarkan trend historis.

## 🔑 Mendapatkan API Key

1. Daftar gratis di [goldapi.io](https://www.goldapi.io/register)
2. Verifikasi email Anda
3. Copy API key dari dashboard
4. Paste ke `backend/app.py`

Free tier: 1000 requests/bulan (cukup untuk testing dan penggunaan normal)

## 📁 Struktur Proyek

```
silver-price-predictor/
├── backend/
│   └── app.py              # Flask API server
├── frontend/
│   └── index.html          # Frontend aplikasi
├── data/
│   └── sample_silver_data.csv  # Sample data
├── requirements.txt        # Python dependencies
├── .gitignore
└── README.md
```

## 🤝 Kontribusi

Pull requests are welcome! Untuk perubahan besar, silakan buka issue terlebih dahulu.

## 📝 Lisensi

[MIT](https://choosealicense.com/licenses/mit/)

## 👨‍💻 Author

Dibuat dengan ❤️ untuk analisis harga silver real-time

## 🔮 Pengembangan Selanjutnya

- [ ] Notifikasi harga via email/telegram
- [ ] Export data ke CSV/Excel
- [ ] Perbandingan dengan gold/platinum
- [ ] Model ML yang lebih advanced (LSTM)
- [ ] Mobile responsive optimization
- [ ] Dark mode theme
