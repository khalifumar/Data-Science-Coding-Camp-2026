import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import streamlit as st

# Set page configuration
st.set_page_config(page_title="Bike Sharing Analysis Dashboard", layout="wide")

# Load Data
@st.cache_data
def load_data():
    df = pd.read_csv("bike_sharing_data_cleaned.csv")
    # Pastikan dteday dalam format datetime
    df['dteday'] = pd.to_datetime(df['dteday'])
    return df

day_df = load_data()

# --- Header Section ---
st.title("📊 Bike Sharing Analysis Dashboard")
st.markdown("""
Dashboard ini menyajikan analisis pengaruh faktor lingkungan (musim dan cuaca) terhadap jumlah penyewaan sepeda.
""")

# --- Sidebar ---
with st.sidebar:
    st.image("https://github.com/dicodingacademy/assets/raw/main/logo.png", width=200)
    st.header("Filter & Info")
    st.write("Proyek Analisis Data: Bike Sharing")
    st.write("**Nama:** Daffa Apsari Aprila Nala Muhaemin")
    
    # Menambahkan filter rentang tanggal (opsional)
    min_date = day_df["dteday"].min()
    max_date = day_df["dteday"].max()
    
    start_date, end_date = st.date_input(
        label='Rentang Waktu',
        min_value=min_date,
        max_value=max_date,
        value=[min_date, max_date]
    )

# Filter data berdasarkan tanggal
main_df = day_df[(day_df["dteday"] >= str(start_date)) & 
                (day_df["dteday"] <= str(end_date))]

# --- Layout Utama ---
col1, col2 = st.columns(2)

# Pertanyaan 1: Pengaruh Musim
with col1:
    st.subheader("1. Pengaruh Musim")
    fig, ax = plt.subplots(figsize=(10, 6))
    
    season_data = main_df.groupby('season')['total_rentals'].mean().sort_values(ascending=False).reset_index()
    
    sns.barplot(
        data=season_data, 
        x='season', 
        y='total_rentals', 
        palette="viridis",
        ax=ax
    )
    
    ax.set_title("Rata-rata Penyewaan per Musim", fontsize=15)
    ax.set_xlabel("Musim")
    ax.set_ylabel("Rata-rata Penyewaan")
    st.pyplot(fig)
    
    with st.expander("Lihat Detail Insight Musim"):
        st.write("""
        - **Musim Panas** dan **Musim Gugur** menunjukkan permintaan tertinggi.
        - **Musim Semi** memiliki tingkat penyewaan paling rendah dibandingkan musim lainnya.
        """)

# Pertanyaan 2: Pengaruh Kondisi Cuaca
with col2:
    st.subheader("2. Pengaruh Kondisi Cuaca")
    fig, ax = plt.subplots(figsize=(10, 6))
    
    weather_data = main_df.groupby('weathersit')['total_rentals'].mean().sort_values(ascending=False).reset_index()
    
    sns.barplot(
        data=weather_data, 
        x='weathersit', 
        y='total_rentals', 
        palette="magma",
        ax=ax
    )
    
    ax.set_title("Rata-rata Penyewaan per Kondisi Cuaca", fontsize=15)
    ax.set_xlabel("Kondisi Cuaca")
    ax.set_ylabel("Rata-rata Penyewaan")
    st.pyplot(fig)
    
    with st.expander("Lihat Detail Insight Cuaca"):
        st.write("""
        - Penyewaan melonjak drastis saat cuaca **Cerah**.
        - Terjadi penurunan signifikan saat cuaca memasuki kondisi **Hujan Ringan/Salju**.
        """)

# --- Footer ---
st.markdown("---")