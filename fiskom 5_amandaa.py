import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# --- Load Data ---
# Pastikan file Excel ada di folder yang sama dengan script ini
FILE_PATH = "data_simulasi_50_siswa_20_soal.xlsx"

@st.cache_data
def load_data():
    return pd.read_excel(FILE_PATH)

df = load_data()

# --- Judul Dashboard ---
st.title("📊 Dashboard Analisis Hasil Belajar Siswa")

# --- Statistik Umum ---
st.header("Statistik Umum")
st.write(f"Jumlah siswa: **{df.shape[0]}**")
st.write(f"Jumlah soal: **{df.shape[1]}**")

# --- Hitung Statistik ---
mean_per_soal = df.mean()
mean_per_siswa = df.mean(axis=1)

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# ======================================================
# KONFIGURASI HALAMAN
# ======================================================
st.set_page_config(
    page_title="Dashboard Hasil Belajar Siswa",
    layout="wide"
)

st.title("📊 Dashboard Analisis Hasil Belajar Siswa")
st.write("Analisis otomatis berdasarkan data jawaban siswa")

# ======================================================
# LOAD DATA
# ======================================================
uploaded_file = st.file_uploader(
    "Upload File Excel",
    type=["xlsx"]
)

if uploaded_file is not None:

    df = pd.read_excel(uploaded_file)

    st.success("Data berhasil dimuat ✅")

    # ==================================================
    # HITUNG NILAI TOTAL
    # ==================================================
    df["Total_Nilai"] = df.sum(axis=1)

    jumlah_siswa = len(df)
    jumlah_soal = len(df.columns) - 1

    # ==================================================
    # KPI UTAMA
    # ==================================================
    st.header("1️⃣ Statistik Nilai")

    col1, col2, col3 = st.columns(3)

    col1.metric("Jumlah Siswa", jumlah_siswa)
    col2.metric("Rata-rata Nilai", round(df["Total_Nilai"].mean(), 2))
    col3.metric("Nilai Tertinggi", df["Total_Nilai"].max())

    # ==================================================
    # DISTRIBUSI NILAI
    # ==================================================
    st.header("2️⃣ Distribusi Nilai Siswa")

    fig1, ax1 = plt.subplots()
    ax1.hist(df["Total_Nilai"], bins=10)
    ax1.set_xlabel("Nilai")
    ax1.set_ylabel("Jumlah Siswa")
    ax1.set_title("Histogram Nilai Siswa")

    st.pyplot(fig1)

    # ==================================================
    # KATEGORI HASIL BELAJAR
    # ==================================================
    st.header("3️⃣ Kategori Hasil Belajar")

    def kategori(nilai):
        if nilai >= 70:
            return "Tinggi"
        elif nilai >= 50:
            return "Sedang"
        else:
            return "Rendah"

    df["Kategori"] = df["Total_Nilai"].apply(kategori)

    kategori_count = df["Kategori"].value_counts()

    fig2, ax2 = plt.subplots()
    kategori_count.plot(kind="bar", ax=ax2)
    ax2.set_title("Kategori Hasil Belajar")

    st.pyplot(fig2)

    # ==================================================
    # ANALISIS BUTIR SOAL (TINGKAT KESULITAN)
    # ==================================================
    st.header("4️⃣ Analisis Tingkat Kesulitan Soal")

    soal_cols = df.columns[:-3]  # kolom soal saja

    tingkat_kesulitan = df[soal_cols].mean()

    fig3, ax3 = plt.subplots()
    tingkat_kesulitan.plot(kind="line", marker="o", ax=ax3)
    ax3.set_title("Rata-rata Skor Tiap Soal")
    ax3.set_ylabel("Rata-rata Skor")

    st.pyplot(fig3)

    # ==================================================
    # KLASIFIKASI SOAL
    # ==================================================
    st.subheader("Kategori Kesulitan Soal")

    def kategori_soal(mean):
        if mean >= 3:
            return "Mudah"
        elif mean >= 2:
            return "Sedang"
        else:
            return "Sulit"

    analisis_soal = pd.DataFrame({
        "Rata-rata": tingkat_kesulitan,
        "Kategori": tingkat_kesulitan.apply(kategori_soal)
    })

    st.dataframe(analisis_soal)

    # ==================================================
    # RANKING SOAL
    # ==================================================
    st.header("5️⃣ Ranking Soal")

    ranking = tingkat_kesulitan.sort_values(ascending=False)

    fig4, ax4 = plt.subplots()
    ranking.plot(kind="bar", ax=ax4)
    ax4.set_title("Ranking Soal (Mudah → Sulit)")
    ax4.set_ylabel("Rata-rata Skor")

    st.pyplot(fig4)

    # ==================================================
    # TABEL DATA
    # ==================================================
    st.header("6️⃣ Data Lengkap")
    st.dataframe(df)

else:
    st.info("Silakan upload file Excel terlebih dahulu.")