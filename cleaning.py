import pandas as pd
import re

# 1. Membaca file hasil scraping
input_file = "hasil_scraping_baru.csv"
output_file = "hasil_cleaning_baru.csv"

print(f"Membaca file {input_file}...")
df = pd.read_csv(input_file)

print(f"Jumlah baris awal: {len(df)}")

# 2. Fungsi pembersihan teks dasar
def clean_text(text):
    if pd.isna(text):
        return ""
    
    # Ubah ke string
    text = str(text)
    
    # Hapus URL/Link (http/https/t.co)
    text = re.sub(r"http\S+|www\S+|https\S+", "", text, flags=re.MULTILINE)
    
    # Hapus mention akun (misal: @username)
    text = re.sub(r"@\w+", "", text)
    
    # Hapus simbol tagar '#' tapi pertahankan teks katanya (opsional, atau hapus semua)
    text = re.sub(r"#", "", text)
    
    # Hapus karakter khusus/emoji berlebih (menyisakan huruf, angka, spasi, dan tanda baca umum)
    text = re.sub(r"[^\w\s.,?!'-]", " ", text)
    
    # Hapus spasi berlebih atau baris baru
    text = re.sub(r"\s+", " ", text).strip()
    
    return text

# Terapkan fungsi cleaning ke kolom 'teks'
df['teks_bersih'] = df['teks'].apply(clean_text)

# 3. Hapus baris yang teks bersihnya kosong atau terlalu pendek (misal < 5 karakter)
df = df[df['teks_bersih'].str.len() > 5]

# 4. Hapus duplikasi berdasarkan teks yang dibersihkan atau ID
df = df.drop_duplicates(subset=['id'])
df = df.drop_duplicates(subset=['teks_bersih'])

# Simpan hasil cleaning ke file baru
df.to_csv(output_file, index=False, encoding="utf-8-sig")

print("\n=== PEMBERSIHAN DATA SELESAI ===")
print(f"Jumlah data bersih tersisa: {len(df)}")
print(f"File bersih tersimpan sebagai: {output_file}")