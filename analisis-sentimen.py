import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Membaca data hasil cleaning
df = pd.read_csv('hasil_cleaning_baru.csv')

# 2. Kamus leksikon sentimen (Kata Positif dan Negatif)
positive_words = [
    'bantu', 'membantu', 'mendukung', 'setuju', 'bagus', 'positif', 'jelas', 
    'aman', 'lancar', 'solusi', 'adil', 'sukses', 'baik', 'mudah', 'menyederhanakan'
]

negative_words = [
    'berat', 'beban', 'keberatan', 'susah', 'mahal', 'protes', 'tolak', 
    'menolak', 'rumit', 'rugi', 'bingung', 'masalah', 'pemberatan', 'kaget', 
    'cemas', 'khawatir', 'bebankan'
]

# 3. Fungsi analisis sentimen sederhana
def analyze_sentiment(text):
    text_lower = str(text).lower()
    pos_count = sum(1 for word in positive_words if word in text_lower)
    neg_count = sum(1 for word in negative_words if word in text_lower)
    
    if pos_count > neg_count:
        return 'Positif'
    elif neg_count > pos_count:
        return 'Negatif'
    else:
        return 'Netral'

# Terapkan fungsi ke kolom teks bersih
df['sentimen'] = df['teks_bersih'].apply(analyze_sentiment)

# Simpan dataframe hasil analisis sentimen ke file CSV baru
output_file = 'hasil_analisis_sentimen_baru.csv'
df.to_csv(output_file, index=False, encoding='utf-8-sig')

# 4. Hitung distribusi sentimen
sentiment_counts = df['sentimen'].value_counts()
print("=== DISTRIBUSI SENTIMEN ===")
print(sentiment_counts)
print(f"\nFile berhasil disimpan sebagai: {output_file}")

# 5. Membuat dan menyimpan visualisasi grafik batang
plt.figure(figsize=(8, 5))
sns.set_theme(style="whitegrid")
ax = sns.barplot(
    x=sentiment_counts.index, 
    y=sentiment_counts.values, 
    palette=['#4c72b0', '#55a868', '#c44e52']
)
plt.title('Distribusi Sentimen Diskursus PPh Pasal 22 Marketplace di Platform X', fontsize=12, fontweight='bold', pad=15)
plt.xlabel('Kategori Sentimen', fontsize=10)
plt.ylabel('Jumlah Dokumen', fontsize=10)

# Tambahkan label angka dan persentase di atas grafik
for p in ax.patches:
    ax.annotate(
        f'{int(p.get_height())} ({p.get_height()/len(df)*100:.1f}%)',
        (p.get_x() + p.get_width() / 2., p.get_height()),
        ha='center', va='center',
        xytext=(0, 5),
        textcoords='offset points',
        fontsize=10, fontweight='bold'
    )

plt.tight_layout()
plt.savefig('distribusi_sentimen.png', dpi=300)
plt.show()