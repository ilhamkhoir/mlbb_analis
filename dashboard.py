import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud

# --- KONFIGURASI HALAMAN ---
st.set_page_config(page_title="MLBB Sentiment Dashboard", layout="wide")

# --- STYLE CSS (Opsional agar tampilan lebih rapi) ---
st.markdown("""
    <style>
    .main { background-color: #f5f7f9; }
    .stMetric { background-color: #ffffff; padding: 15px; border-radius: 10px; box-shadow: 0 2px 4px rgba(0,0,0,0.05); }
    </style>
    """, unsafe_allow_html=True)

# --- JUDUL ---
st.title("🎮 Mobile Legends Player Sentiment Analysis")
st.markdown("Dashboard ini menganalisis ribuan ulasan pemain dari Google Play Store.")

# --- LOAD DATA ---
@st.cache_data
def load_data():
    # Ganti path jika file kamu berada di lokasi berbeda
    df = pd.read_csv('data/mobile_legends_reviews.csv')
    df['at'] = pd.to_datetime(df['at'])
    return df

try:
    df = load_data()

    # --- SIDEBAR FILTER ---
    st.sidebar.header("Filter Analisis")
    
    # Filter Rentang Rating
    score_range = st.sidebar.multiselect(
        "Pilih Rating:",
        options=[1, 2, 3, 4, 5],
        default=[1, 5]
    )
    
    # Filter Berdasarkan Kata Kunci
    search_query = st.sidebar.text_input("Cari Kata Kunci (contoh: lag, skin, toxic):")

    # Terapkan Filter
    filtered_df = df[df['score'].isin(score_range)]
    if search_query:
        filtered_df = filtered_df[filtered_df['content'].str.contains(search_query, case=False, na=False)]

    # --- METRIK UTAMA ---
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Total Ulasan", f"{len(df):,}")
    with col2:
        st.metric("Rating Rata-rata", round(df['score'].mean(), 2))
    with col3:
        st.metric("Ulasan Negatif (★1)", f"{len(df[df['score'] == 1]):,}")
    with col4:
        st.metric("Data Terfilter", len(filtered_df))

    st.divider()

    # --- VISUALISASI ---
    row1_col1, row1_col2 = st.columns([1, 1.5])

    with row1_col1:
        st.subheader("📊 Distribusi Rating")
        fig_bar, ax_bar = plt.subplots(figsize=(8, 6))
        sns.countplot(x='score', data=df, palette='viridis', ax=ax_bar)
        ax_bar.set_title("Jumlah Ulasan Per Bintang")
        st.pyplot(fig_bar)

    with row1_col2:
        st.subheader("☁️ WordCloud: Apa Kata Pemain?")
        if not filtered_df.empty:
            # Menyiapkan teks (membersihkan NaN)
            all_text = " ".join(filtered_df['content'].dropna().astype(str)).lower()
            
            # Stopwords sederhana
            custom_stopwords = set(["game", "ml", "mobile", "legends", "the", "and", "please", "moonton", "saya", "ini", "ada", "yang"])
            
            wc = WordCloud(
                width=1000, height=600, 
                background_color='white',
                stopwords=custom_stopwords,
                colormap='Set2'
            ).generate(all_text)
            
            fig_wc, ax_wc = plt.subplots()
            ax_wc.imshow(wc, interpolation='bilinear')
            ax_wc.axis('off')
            st.pyplot(fig_wc)
        else:
            st.warning("Tidak ada data untuk ditampilkan pada WordCloud.")

    # --- TABEL DATA ---
    st.divider()
    st.subheader("📋 Detail Ulasan")
    st.dataframe(
        filtered_df[['at', 'userName', 'score', 'content']].sort_values(by='at', ascending=False),
        use_container_width=True
    )

    # --- TOMBOL DOWNLOAD ---
    csv = filtered_df.to_csv(index=False).encode('utf-8')
    st.download_button(
        label="📥 Download Data Hasil Filter (CSV)",
        data=csv,
        file_name='hasil_filter_mlbb.csv',
        mime='text/csv',
    )

except Exception as e:
    st.error(f"Terjadi kesalahan: {e}")
    st.info("Pastikan file 'data/mobile_legends_reviews.csv' tersedia di folder yang benar.")