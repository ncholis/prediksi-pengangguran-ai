# -*- coding: utf-8 -*-
"""
src/data/merge_agegroup_panel.py :

Menggabung panel CSV pengangguran berdasarkan kelompok umur
(tahun 2021–2024) menjadi format long, siap analisis.
"""

import pandas as pd
from pathlib import Path
import re

AGE_COL = "Golongan Umur"
MONTH_COLS = ["Feb", "Ags"]  # Pertama kolom schema (Februari/Agustus)

def load_agegroup(path: Path, year: int) -> pd.DataFrame:
    df = pd.read_csv(path, skiprows=4)
    # Rename otomatis kolom pertama 4
    df = df.rename(columns={
        df.columns[0]: AGE_COL,
        df.columns[1]: MONTH_COLS[0],
        df.columns[2]: MONTH_COLS[1]
    })
    # Hanya baris yang mengandung rentang umur (misal "15–19", "60+")
    mask = df[AGE_COL].astype(str).str.match(r'^\d+\s*[\–\-\+]\d+|\d+\s*\+$')
    df = df.loc[mask].copy()
    df["Tahun"] = year
    # Konversi angka ke numeric
    for c in MONTH_COLS:
        df[c] = pd.to_numeric(df[c].astype(str).str.replace(",", "."), errors="coerce")
    # Melt ke format long
    df_long = df.melt(
        id_vars=[AGE_COL, "Tahun"],
        value_vars=MONTH_COLS,
        var_name="Bulan",
        value_name="Jumlah_Ribu"
    )
    return df_long

def merge_agegroup_panel(file_years: list[tuple[str,int]]):
    df_list = [load_agegroup(Path(fp), yr) for fp, yr in file_years]
    df_panel = pd.concat(df_list, ignore_index=True)
    df_panel["Jumlah_Ribu"] = df_panel["Jumlah_Ribu"].astype(float)
    return df_panel

def main():
    file_years = [
        ("data/raw/tpt_agegroup_nasional_2021.csv", 2021),
        ("data/raw/tpt_agegroup_nasional_2022.csv", 2022),
        ("data/raw/tpt_agegroup_nasional_2023.csv", 2023),
        ("data/raw/tpt_agegroup_nasional_2024.csv", 2024)
    ]
    df = merge_agegroup_panel(file_years)
    # Urutkan dan simpan ke CSV final
    df = df.sort_values(["Tahun", AGE_COL, "Bulan"])
    output = Path("data/processed/tpt_agegroup_panel.csv")
    output.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(output, index=False)
    print(f"✅ Panel data disimpan ke '{output}' (baris: {len(df)})")

if __name__ == "__main__":
    main()