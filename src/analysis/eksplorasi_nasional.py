# src/analysis/eksplorasi_nasional.py

import pandas as pd
from pathlib import Path

# Load semua dataset nasional
base = Path("data/processed")
df_gender = pd.read_csv(base / "tpt_gender_panel.csv")
df_urban = pd.read_csv(base / "tpt_urban_panel.csv")
df_age = pd.read_csv(base / "tpt_agegroup_panel.csv")
df_edu = pd.read_csv(base / "tpt_education_panel.csv")

print("✅ Dataset loaded")
print(f"Gender: {df_gender.shape}, Urban: {df_urban.shape}, Age: {df_age.shape}, Edu: {df_edu.shape}\n")

# ============================
# 📊 GENDER GAP (dinamis)
# ============================
df_pivot_gender = df_gender.pivot(index='Tahun', columns='Jenis_Kelamin', values='TPT_Persen')
if set(['Laki - Laki', 'Perempuan']).issubset(df_pivot_gender.columns):
    df_pivot_gender['gender_gap'] = df_pivot_gender['Laki - Laki'] - df_pivot_gender['Perempuan']
    print("🧠 GENDER GAP:\n", df_pivot_gender['gender_gap'].round(2))
else:
    print("⚠️ Gender gap tidak bisa dihitung karena label kolom tidak konsisten.")

# ============================
# 🏙️ URBAN GAP (dinamis)
# ============================
df_pivot_urban = df_urban.pivot(index='Tahun', columns='Daerah', values='TPT_Persen')
available_cols = df_pivot_urban.columns.str.lower()

if 'perkotaan' in available_cols and 'perdesaan' in available_cols:
    df_pivot_urban['urban_gap'] = df_pivot_urban['Perkotaan'] - df_pivot_urban['Perdesaan']
    print("\n🌍 URBAN GAP:\n", df_pivot_urban['urban_gap'].round(2))
else:
    print("⚠️ Urban gap tidak bisa dihitung karena label kolom tidak konsisten.")

# ============================
# 👶 AGE GROUP PROPORTIONS (dinamis)
# ============================
df_age['Tahun'] = df_age['Tahun'].astype(int)
age_pivot = df_age.pivot_table(index='Tahun', columns='Golongan Umur', values='Jumlah_Ribu', aggfunc='sum')
age_prop = age_pivot.div(age_pivot.sum(axis=1), axis=0) * 100
print("\n👶 PROPORSI PENGANGGURAN PER USIA (%):")
print(age_prop.round(2).head())

# Tambahkan proporsi usia muda (otomatis grup 15–24 jika tersedia)
youth_cols = [col for col in age_pivot.columns if col.startswith('15') or col.startswith('20')]
if youth_cols:
    age_prop['prop_youth_15_24'] = age_pivot[youth_cols].sum(axis=1) / age_pivot.sum(axis=1) * 100
    print("\n👶 Proporsi usia muda (15–24):\n", age_prop['prop_youth_15_24'].round(2))
else:
    print("⚠️ Kolom usia muda (15–24) tidak ditemukan secara eksplisit.")

# ============================
# 🎓 PENDIDIKAN ANALYSIS (dinamis)
# ============================
edu_avg = df_edu.groupby('Tingkat_Pendidikan')['TPT_Persen'].mean().sort_values(ascending=False)
print("\n🎓 Rata-rata TPT per Pendidikan:\n", edu_avg.round(2))

# ============================
# 📌 Summary
# ============================

print("\n📌 Rangkuman Otomatis Insight Nasional:")
if 'gender_gap' in df_pivot_gender:
    print(f"- Kesenjangan gender rata-rata: {df_pivot_gender['gender_gap'].mean():.2f} persen.")
if 'urban_gap' in df_pivot_urban:
    print(f"- Urban gap rata-rata: {df_pivot_urban['urban_gap'].mean():.2f} persen.")
if 'prop_youth_15_24' in age_prop:
    print(f"- Rata-rata proporsi usia muda (15–24): {age_prop['prop_youth_15_24'].mean():.2f}%.")
print(f"- Pendidikan dengan TPT tertinggi: {edu_avg.idxmax()} ({edu_avg.max():.2f}%).")
