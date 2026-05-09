# 🚀 CVision AI - Talent Intelligence Dashboard

## 📌 Deskripsi Proyek
CVision AI adalah platform analisis data yang dirancang untuk menjembatani kesenjangan kompetensi antara **Curriculum Vitae (CV) pelamar** dan **kebutuhan industri (Job Description)**. Proyek ini dibangun untuk membantu tim AI Engineer dalam mengembangkan algoritma *Applicant Tracking System* (ATS) yang lebih adil dan presisi.

Proyek ini merupakan bagian dari Capstone Project Dicoding Cohort 2026 dengan tema **Future-Ready Work & Economy**.

## 👥 Tim Data Science (CC26-PSU231)
- **Fatimah Azzahra** (Fokus: Analisis Data Curriculum Vitae)
- **Hasya Nisrina Afifah H** (Fokus: Analisis Data Job Description)

## ✨ Fitur Utama
1. **Skill Extraction (NLP):** Memproses teks mentah dari CV dan lowongan kerja menggunakan *Regular Expression* untuk mengekstrak kata kunci keahlian teknis dan manajerial.
2. **A/B Testing:** - Uji statistik terhadap bias panjang teks CV di berbagai kategori pekerjaan.
   - Uji statistik terhadap minat pelamar (*views*) pada lowongan *Remote* vs *On-site*.
3. **Interactive Dashboard:** Visualisasi data berbasis Streamlit untuk menyajikan *insight* secara komprehensif.

## 📂 Struktur Direktori
```text
cvision-dashboard/
│
├── data/
│   ├── Cleaned_Resume_Final.csv     # Data CV pelamar (Hasil Cleaning & FE)
│   └── Cleaned_JobDesc_Final.csv    # Data Lowongan (Hasil Cleaning & FE)
│
├── app.py                           # Kode utama Streamlit Dashboard
├── requirements.txt                 # Daftar library Python yang dibutuhkan
├── Proses_Analisis_Data.ipynb       # Notebook proses Data Wrangling hingga EDA
└── README.md                        # Dokumentasi proyek (File ini)
```
## ⚙️ Panduan Setup & Instalasi (Menjalankan secara Lokal)
1. Clone Repository
Buka terminal dan jalankan perintah berikut untuk mengunduh repository ini:
```bash
git clone [https://github.com/araa-w/cvision-dashboard.git](https://github.com/araa-w/cvision-dashboard.git)
cd cvision-dashboard
```
2. Install Dependencies
Pastikan Python sudah terinstal di perangkat Anda. Lalu, instal semua library yang dibutuhkan dengan mengeksekusi:
```bash
pip install -r requirements.txt
```
3. Jalankan Aplikasi
Setelah proses instalasi selesai, jalankan server Streamlit dengan perintah:
```bash
streamlit run app.py
```

## 🌐 Deployment (Live App)
Dashboard ini telah di-deploy menggunakan Streamlit Community Cloud dan dapat diakses publik melalui tautan berikut:
https://cvision-dashboard.streamlit.app/
