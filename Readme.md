# 🌦️ Weather Prediction AI

Weather Prediction AI adalah aplikasi prediksi cuaca untuk **kota Medan** yang dikembangkan menggunakan pendekatan **Soft Computing**, yaitu Artificial Neural Network (ANN), Fuzzy Logic, dan Particle Swarm Optimization (PSO). Aplikasi ini terdiri dari **backend berbasis FastAPI** sebagai penyedia layanan prediksi dan **frontend berbasis React** sebagai antarmuka pengguna.

---

## Deskripsi Singkat

Aplikasi ini bertujuan untuk memprediksi kondisi cuaca berdasarkan beberapa parameter meteorologi seperti suhu rata-rata (tavg), kelembaban relatif (rh), dan kecepatan angin (ws). Model prediksi dibangun menggunakan pendekatan ensemble Soft Computing sehingga mampu memberikan hasil prediksi yang lebih adaptif dan fleksibel.

---

---

## Konfigurasi dan Menjalankan Backend (FastAPI)

Pertama, masuk ke folder backend:

```bash
cd backend

*Lalu buat virtual environment (Opsional)
python -m venv venv

*Lalu aktifkan Virtual Environment
    -Windows (venv\Scripts\activate)
    -Linux/Mac (source venv/bin/activate)

*Install seluruh library python yang dibutuhkan
pip install fastapi uvicorn pydantic numpy joblib scikit-learn

*Jalankan server API
uvicorn backend.src.api:app --reload

*Jika berhasil, API akan berjalan di:
http://127.0.0.1:8000/docs

## Konfigurasi dan Menjalankan Frontend (React + Vite)

```

\*Masuk ke folder frontend
cd frontend

\*Install depedency Frontend
npm install

\*Jalankan server vite
npm run dev

\*Frontend akan berjalan di:
http://localhost:5173
