# -*- coding: utf-8 -*-
"""
Gabungkan data TPT & TPAK per provinsi dari file CSV BPS (2022–2025)
Menjadi satu panel bersih: data/processed/tpt_tpak_prov_panel.csv
"""

import pandas as pd
from pathlib import Path

def load_year_data(filepath: str, year: int) -> pd.DataFrame:
    """
    Membaca file CSV format freeze BPS: TPT (Februari, Agustus) per provinsi.
    File memiliki 4 baris metadata dan hanya kolom TPT (tanpa TPAK).
    """
    df = pd.read_csv(filepath, skiprows=4, names=["Provinsi", "TPT_Feb", "TPT_Ags", "TPT_Yearly"])

    # Hapus baris kosong dan agregat nasional
    df = df.dropna(subset=["TPT_Feb", "TPT_Ags"], how="all")
    df = df[~df["Provinsi"].str.upper().str.contains("INDONESIA")]

    # Tambahkan kolom Tahun
    df["Tahun"] = year

    # Konversi ke numerik
    df["TPT_Feb"] = pd.to_numeric(df["TPT_Feb"], errors="coerce")
    df["TPT_Ags"] = pd.to_numeric(df["TPT_Ags"], errors="coerce")

    # Hitung rata-rata TPT
    df["TPT_mean"] = df[["TPT_Feb", "TPT_Ags"]].mean(axis=1)

    # Tambahkan kolom kosong untuk TPAK agar konsisten dengan struktur panel
    df["TPAK_Feb"] = None
    df["TPAK_Ags"] = None
    df["TPAK_mean"] = None

    # Urutan kolom akhir
    return df[[
        "Provinsi", "Tahun",
        "TPT_Feb", "TPT_Ags", "TPT_mean",
        "TPAK_Feb", "TPAK_Ags", "TPAK_mean"
    ]]

def main():
    # Daftar file CSV dan tahunnya
    file_years = [
        ("data/raw/tpt_tpak_prov_2019.csv", 2019),
        ("data/raw/tpt_tpak_prov_2020.csv", 2020),
        ("data/raw/tpt_tpak_prov_2021.csv", 2021),
        ("data/raw/tpt_tpak_prov_2022.csv", 2022),
        ("data/raw/tpt_tpak_prov_2023.csv", 2023),
        ("data/raw/tpt_tpak_prov_2024.csv", 2024),
        ("data/raw/tpt_tpak_prov_2025.csv", 2025),
    ]

    # Gabungkan semua tahun
    panel_df = pd.concat([load_year_data(fp, yr) for fp, yr in file_years], ignore_index=True)
    panel_df = panel_df.sort_values(["Provinsi", "Tahun"])

    # Simpan hasil panel
    output_path = Path("data/processed/tpt_tpak_prov_panel.csv")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    panel_df.to_csv(output_path, index=False)
    print(f"✅ Panel provinsi disimpan ke: {output_path} (baris: {len(panel_df)})")

if __name__ == "__main__":
    main()
