import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud
import os

# 1. Konfigurasi Path
DATA_PATH = 'data/mobile_legends_reviews.csv'
OUTPUT_DIR = 'output'

# Membuat folder output jika belum ada
if not os.path.exists(OUTPUT_DIR):
    os.makedirs(OUTPUT_DIR)

def run_analysis():
    print("🚀 Memulai proses analisis...")

    # 2. Load Data
    try:
        df = pd.read_csv(DATA_PATH)
        print(f"✅ Data berhasil dimuat: {len(df)} ulasan ditemukan.")
    except FileNotFoundError:
        print(f"❌ Error: File '{DATA_PATH}' tidak ditemukan!")
        return

    # 3. Analisis Distribusi Rating
    print("📊 Menghitung distribusi rating...")
    plt.figure(figsize=(10, 6))
    sns.countplot(x='score', data=df, palette='magma')
    plt.title('Distribusi Rating Mobile Legends', fontsize=15)
    plt.xlabel('Rating (1-5)', fontsize=12)
    plt.ylabel('Jumlah Ulasan', fontsize=12)
    plt.savefig(f'{OUTPUT_DIR}/distribusi_rating.png')
    print(f"✅ Grafik distribusi disimpan di {OUTPUT_DIR}/distribusi_rating.png")

    # 4. Analisis Keluhan (Rating 1) menggunakan WordCloud
    print("☁️ Membuat WordCloud untuk ulasan negatif...")
    ulasan_negatif = df[df['score'] == 1]['content'].astype(str)
    teks_gabungan = " ".join(ulasan_negatif).lower()

    # Daftar kata yang diabaikan (Stopwords)
    stop_words = ["game", "ml", "mobile", "legends", "moonton", "please", "the", "and", "saya", "ini", "ada", "yang", "di"]

    wc = WordCloud(
        width=1200,
        height=800,
        background_color='white',
        stopwords=set(stop_words),
        colormap='Reds',
        max_words=100
    ).generate(teks_gabungan)

    plt.figure(figsize=(12, 8))
    plt.imshow(wc, interpolation='bilinear')
    plt.axis('off')
    plt.title('Topik Keluhan Utama (Rating 1)', fontsize=18)
    plt.savefig(f'{OUTPUT_DIR}/wordcloud_negatif.png')
    print(f"✅ WordCloud disimpan di {OUTPUT_DIR}/wordcloud_negatif.png")

    # 5. Mencari Kata Kunci Spesifik (Misal: Matchmaking)
    keyword = "matchmaking"
    count = df[df['content'].str.contains(keyword, case=False, na=False)].shape[0]
    print(f"\n🔍 Hasil Pencarian Kata Kunci:")
    print(f"Kata '{keyword}' muncul di {count} ulasan.")

    print("\n✨ Analisis Selesai! Cek folder 'output' untuk melihat hasil gambar.")

if __name__ == "__main__":
    run_analysis()