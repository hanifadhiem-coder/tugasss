import pandas as pd

# Membaca file CSV
df = pd.read_csv("calon_tni[1].csv")

# --- Statistik dasar ---
print("=== DATA TINGGI BADAN ===")
print(df, "\n")

print("=== STATISTIK DASAR ===")
print(df['tinggi'].describe(), "\n")

# Menghitung rata-rata tinggi
rata_rata = df['tinggi'].mean()
print(f"Rata-rata tinggi badan: {rata_rata:.2f} cm\n")

# Calon di atas rata-rata
di_atas_rata = df[df['tinggi'] > rata_rata]
print("=== CALON DI ATAS RATA-RATA TINGGI ===")
print(di_atas_rata[['nama', 'tinggi']], "\n")

# Urutan dari tertinggi ke terendah
urut_tinggi = df.sort_values(by='tinggi', ascending=False)
print("=== URUTAN DARI TERTINGGI KE TERENDAH ===")
print(urut_tinggi[['nama', 'tinggi']], "\n")

# --- Kategori tinggi ---
def kategori_tinggi(t):
    if t < 170:
        return "Pendek"
    elif 170 <= t < 180:
        return "Sedang"
    else:
        return "Tinggi"

df['kategori'] = df['tinggi'].apply(kategori_tinggi)

print("=== DATA DENGAN KATEGORI ===")
print(df[['nama', 'tinggi', 'kategori']], "\n")

# Jumlah calon per kategori
print("=== JUMLAH CALON PER KATEGORI ===")
print(df['kategori'].value_counts(), "\n")

# Statistik lanjutan
print("=== STATISTIK LANJUTAN ===")
print(f"Tinggi maksimum: {df['tinggi'].max()} cm")
print(f"Tinggi minimum: {df['tinggi'].min()} cm")
print(f"Range tinggi: {df['tinggi'].max() - df['tinggi'].min()} cm")
print(f"Median tinggi: {df['tinggi'].median()} cm")
print(f"Standar deviasi: {df['tinggi'].std():.2f}\n")

# Calon dengan tinggi tertinggi
tertinggi = df[df['tinggi'] == df['tinggi'].max()]
print("=== CALON DENGAN TINGGI TERTINGGI ===")
print(tertinggi[['nama', 'tinggi']])