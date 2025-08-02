# 📊 Prediksi Tren Pengangguran Menggunakan AI dan Data Ekonomi Makro  

Menganalisis dan memprediksi tingkat pengangguran di Indonesia melalui data ekonomi makro publik (terutama dari BPS). Berfokus pada tren historis TPT (Tingkat Pengangguran Terbuka) dan TPAK di tingkat nasional & provinsi, serta mengidentifikasi faktor utama seperti upah per sektor/pendidikan/umur, pendidikan, gender, dan demografis.

---

## 🧭 Overview  
Sasaran utama proyek ini adalah memprediksi **TPT (%) per provinsi per tahun (2022–2025)** dengan memanfaatkan model AI berbasis regresi dan machine learning, serta menggali insight yang dapat dijadikan dasar rekomendasi kebijakan.

---

## 📊 Dataset & Sumber

### 🎯 Sumber Data Utama dari BPS:

### 🎯 Sumber Data Utama dari BPS (klik untuk unduh CSV atau JSON)

- **TPT & TPAK menurut Provinsi (2022–2025)**  
  ➤ https://www.bps.go.id/en/statistics-table/2/NTQzIzI%3D/tingkat-pengangguran-terbuka-menurut-provinsi.html

- **TPT menurut Golongan Umur (Nasional, Freeze 2021–2024/Sakernas Feb–Ags)**  
  ➤ https://www.bps.go.id/id/statistics-table/2/MjQwMSMy/pengangguran-menurut-golongan-umur.html?utm_source=chatgpt.com

- **TPT menurut Tingkat Pendidikan (National & Provinsi Freeze 2024–2025)**  
  ➤ https://jabar.bps.go.id/id/statistics-table/2/ODQxIzI%3D/tingkat-pengangguran-terbuka-menurut-pendidikan-tertinggi-yang-ditamatkan-di-provinsi-jawa-barat.html?utm_source=chatgpt.com

- **TPT menurut Jenis Kelamin (Laki‑Laki / Perempuan)**  
  ➤ https://www.bps.go.id/id/statistics-table/2/MTE3NyMy/tingkat-pengangguran-terbuka-berdasarkan-jenis-kelamin.html?utm_source=chatgpt.com

- **TPT menurut Klasifikasi Wilayah Urban/Perdesaan**  
  ➤ https://www.bps.go.id/id/statistics-table/2/MTE3OCMy/unemployment-rate-by-urban-rural-classification.html?utm_source=chatgpt.com

- **AK menurut Kelompok Umur (Angkatan Kerja & Pengangguran, Feb/Ags)**  
  ➤ https://www.bps.go.id/id/statistics-table/2/Njk4IzI%3D/labor-force--lf--by-age-group.html?utm_source=chatgpt.com

- **Rata-rata Upah menurut Tingkat Pendidikan & 17 Sektor (Freeze Desember 2024)**  
  ➤ https://www.bps.go.id/en/statistics-table/1/MjI2MSMx/rata-rata-upah-gaji-bersih-sebulan-buruh-karyawan-pegawai-menurut-pendidikan-tertinggi-yang-ditamatkan-dan-lapangan-pekerjaan-utama-di-17-sektor-rupiah-2024.html?utm_source=chatgpt.com

- **Rata-rata Upah menurut Kelompok Umur & Jenis Pekerjaan Utama (Freeze Januari 2025)**  
  ➤ https://www.bps.go.id/id/statistics-table/2/MjQ3MCMy/rata-rata-upah-gaji-bersih-sebulan-buruh-karyawan-pegawai-menurut-kelompok-umur-dan-lapangan-pekerjaan-utama.html?utm_source=chatgpt.com


### 📁 Struktur Data (hasil preprocessing)
data/
├── raw/
│ ├── tpt_tpak_prov_.csv
│ ├── tpt_gender_nasional_.csv
│ ├── tpt_urban_nasional_.csv
│ ├── tpt_education_nasional_.csv
│ ├── ak_agegroup_.csv
│ ├── wage_sector_education_.csv
│ └── wage_agegroup_sector_*.csv
|__ processed/
├── tpt_provinsi_panel.csv           # TPT/TPAK per Provinsi dan Tahun
├── tpt_education_panel.csv          # TPT per Tingkat Pendidikan
├── tpt_gender_panel.csv             # TPT per Jenis Kelamin
├── tpt_urban_panel.csv              # TPT per Wilayah Tinggal (Urban/Rural)
├── tpt_agegroup_panel.csv           # TPT per Golongan Umur
├── ak_agegroup_panel.csv            # Angkatan Kerja per Umur
├── wage_sector_education_panel.csv  # Upah rata-rata per sektor dan pendidikan
├── wage_agegroup_sector_panel.csv   # Upah rata-rata per umur

---

## 🧪 Analisis & Metodologi  

**A. Preprocessing Pipeline (src/data/...)**  
- Skrip Python untuk setiap dataset: transformasi CSV BPS (freeze) menjadi panel long‑form siap model.

**B. Fitur (Feature Engineering)**  
- Pivot upah sektor × pendidikan dan kelompok umur × pekerjaan menjadi fitur prediktor.
- Normalisasi dan agregasi untuk pemodelan provinsi.

**C. Modeling & AI**  
- Metode: Random Forest, XGBoost, atau Regresi Linear untuk memprediksi TPT.
- Validasi: train (2022–2024) / test (2025), dengan time‑series CV.
- Interpretabilitas: Feature importance & SHAP values.

**D. AI Support (LLM IBM Granite)**  
- Otomatisasi summary insight dataset & hasil model.
- Klasifikasi zona risiko provinsi berdasar TPT.
- Rekomendasi kebijakan berbasis analisis data.

## 🧪 Analysis Process

Proses analisis proyek ini dirancang secara sistematis untuk mengubah data statistik BPS menjadi insight dan prediksi yang bermanfaat. Berikut adalah tahapan yang telah dan akan dilakukan:

### ✅ Tahap yang Sudah Dilakukan:

1. **Identifikasi Variabel Kunci**  
   - Target: `TPT_mean (%)` (Tingkat Pengangguran Terbuka)
   - Fitur: `TPAK (%)`, AK berdasarkan umur, rata-rata upah per sektor/pendidikan/umur, klasifikasi gender, urban, pendidikan, dsb.

2. **Pengumpulan Data (Data Collection)**  
   - Mengambil data dari 8+ sumber tabel BPS dalam format CSV/JSON.
   - Data mencakup level nasional dan provinsi, periode 2021–2025.

3. **Preprocessing & Transformasi Panel**  
   - Membersihkan dan menyatukan semua data dalam format long-form panel: `Provinsi × Tahun`.
   - Menyusun pipeline Python modular (`src/data/`) untuk tiap dataset.
   - Menyimpan output bersih dalam `data/processed/`.

4. **Konsolidasi Panel Siap Analisis**  
   - Dataset TPT & TPAK panel provinsi
   - Dataset AK menurut umur
   - Dataset TPT berdasarkan pendidikan, gender, wilayah
   - Dataset upah berdasarkan pendidikan, sektor, umur
   - Semua sudah distandardisasi dan siap digunakan sebagai fitur prediksi.

---

### 🔜 Tahapan Selanjutnya:

5. **Feature Engineering & Integrasi Lintas Dataset**  
   - Menggabungkan data upah dan AK ke dalam panel provinsi-tahun.
   - Menghasilkan fitur prediktor seperti `Upah_Uni_Sektor_Pendidikan`, `AK_Umur_20_24`, dll.

6. **Exploratory Data Analysis (EDA)**  
   - Visualisasi distribusi TPT, TPAK, dan upah antar provinsi.
   - Analisis korelasi dan tren antar variabel.
   - Deteksi provinsi dengan TPT tinggi dan outlier variabel.

7. **Modeling (Prediksi TPT)**  
   - Membandingkan model regresi linier, random forest, dan XGBoost.
   - Validasi model (train: 2022–2024, test: 2025).
   - Interpretasi model (SHAP value, feature importance).

8. **Insight & Rekomendasi**  
   - Menganalisis faktor utama penyebab TPT tinggi per provinsi.
   - Rekomendasi kebijakan berbasis data (dengan dukungan LLM).

---

🎯 Proses ini disusun untuk memastikan bahwa analisis tidak hanya akurat secara teknis, tetapi juga memberikan insight bermakna yang bisa digunakan untuk pengambilan keputusan.

---

## 🔍 Insight & Temuan Awal  

- Provinsi dengan upah sektor Informasi tinggi cenderung memiliki TPT rendah.
- Rata rata upah lulusan Universitas Agustus 2024 ≈ Rp 4,96 juta/bulan – tertinggi dibanding lulusan lainnya.
- Lulusan SMA/SMK memiliki TPT lebih tinggi (sekitar 9 %) dibanding lulusan Universitas/Diploma (~5 %).

---

## 📈 Output

- 📒 Notebook EDA & visualisasi (Colab): [link]
- 📊 Presentasi slide insight & kebijakan: [link]
- Dataset ter‑preprocessing tersedia di `data/processed/`

---

## 🎓 Kontribusi & Pengembangan Selanjutnya

- Menambahkan variabel ekonomi nasional (inflasi, IPM, UMR provinsi).
- Dashboard interaktif dengan Streamlit / Dash.
- Data terbaru (freeze 2026+) ketika tersedia dari BPS.
- Eksplorasi model hybrid time-series + ML untuk prediksi lebih akurat.

---

## 📜 Lisensi & Kontak  

- **License**: MIT License  
- **Penulis/Hubungi**:  
  Nama: [Nama Kamu]  
  GitHub: https://github.com/<username>  
  Email: [email@example.com]

---

## 📚 Referensi Resmi & Pendukung  
- Tabel data resmi BPS: TPT per pendidikan, upah sektor, dan upah umur.  
- Studi terkait pengaruh upah dan pendidikan terhadap tingkat pengangguran provinsi.


