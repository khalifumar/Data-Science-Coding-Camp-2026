# 🚲 Bike Sharing Data Analysis Project

Selamat datang di proyek analisis data **Bike Sharing**! Proyek ini mengeksplorasi kumpulan data penyewaan sepeda untuk menemukan pola penggunaan berdasarkan kondisi musim dan cuaca. Analisis ini diakhiri dengan pembuatan dashboard interaktif menggunakan **Streamlit**.

---

## 📌 Deskripsi Proyek
Proyek ini bertujuan untuk menjawab pertanyaan bisnis melalui pendekatan *Data Science* yang terstruktur:
1. **Analisis Musim:** Mengetahui bagaimana transisi musim memengaruhi volume penyewaan sepeda harian.
2. **Analisis Cuaca:** Mengidentifikasi korelasi antara kondisi atmosfer (Cerah, Mendung, Hujan) terhadap minat pengguna.

## 🛠️ Struktur Direktori
```text
.
├── dashboard/
│   ├── dashboard.py               # Script utama dashboard Streamlit
│   └── bike_sharing_data_cleaned.csv # Dataset hasil pembersihan (final)
├── data/
│   ├── day.csv                    # Dataset mentah harian
│   └── hour.csv                   # Dataset mentah per jam
├── notebook.ipynb                 # Proses Wrangling, EDA, hingga Visualisasi
├── README.md                      # Dokumentasi proyek
└── requirements.txt               # Daftar pustaka (dependencies)

🚀 Alur Kerja (Workflow)
1. Tahap Analisis Data (Jupyter Notebook)
Dalam file notebook.ipynb, dilakukan langkah-langkah berikut:

Data Wrangling: Mengumpulkan data, menilai kualitas data (Assessing), dan membersihkan data (Cleaning) seperti menangani outliers atau tipe data yang tidak sesuai.

Exploratory Data Analysis (EDA): Melakukan korelasi antar variabel untuk melihat gambaran besar data.

Visualization: Membuat plot menggunakan Seaborn dan Matplotlib untuk menjawab pertanyaan bisnis secara visual.

2. Tahap Pengembangan Dashboard (Streamlit)
Hasil analisis kemudian dideploy ke dalam dashboard interaktif yang memungkinkan pengguna untuk:

Memfilter data berdasarkan rentang tanggal.

Melihat ringkasan performa melalui Metric Cards (Total, Rata-rata, Puncak Sewa).

Memahami tren melalui grafik batang yang dinamis.

💻 Cara Menjalankan Dashboard
1. Persiapan Lingkungan (Environment)
Disarankan untuk menggunakan Virtual Environment agar tidak mengganggu pustaka sistem Anda.


# Membuat environment
python -m venv venv

# Aktivasi environment (Windows)
venv\Scripts\activate

# Aktivasi environment (Mac/Linux)
source venv/bin/activate


2. Instalasi Dependensi
Instal pustaka yang diperlukan dengan perintah berikut:

pip install -r requirements.txt


3. Menjalankan Dashboard
Masuk ke direktori di mana file dashboard.py berada, lalu jalankan:

streamlit run dashboard/dashboard.py


📊 Teknologi yang Digunakan
Bahasa: Python 3.x
Analisis Data: Pandas, Numpy
Visualisasi: Matplotlib, Seaborn
Dashboard: Streamlit
Format Data: CSV