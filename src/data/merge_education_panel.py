# -*- coding: utf-8 -*-
"""
src/data/merge_education_panel.py

Menggabungkan tabel TPT menurut pendidikan nasional
(tahun 2021–2024) menjadi dataset long‑form panel siap analisis.
"""

import pandas as pd
from pathlib import Path
import re

EDU_COL = "Tingkat_Pendidikan"
MONTH_COLS = ["Feb", "Ags"]

def load_edu(path: Path, year: int) -> pd.DataFrame:
    df = pd.read_csv(path, skiprows=4)
    # rename kolom posisi: header kemungkinan:
    # [0] → “Tingkat Pendidikan”
    # [1] → "TPT - Februari (%)"
    # [2] → "TPT - Agustus (%)"
    df = df.rename(columns={
        df.columns[0]: EDU_COL,
        df.columns[1]: MONTH_COLS[0],
        df.columns[2]: MONTH_COLS[1]
    })
    # Filter baris pendidikan (bukan total/baris penjelasan)
    df = df.loc[df[EDU_COL].notnull() & ~df[EDU_COL].str.contains("Total|Sumber", case=False, na=False)].copy()
    df["Tahun"] = year
    for col in MONTH_COLS:
        df[col] = pd.to_numeric(df[col].astype(str).str.replace(",", "."), errors="coerce")
    # melt menjadi long
    df_long = df.melt(id_vars=[EDU_COL, "Tahun"],
                      value_vars=MONTH_COLS,
                      var_name="Bulan",
                      value_name="TPT_Persen")
    return df_long

def merge_edu_panel(file_years: list[tuple[str,int]]):
    df_list = [load_edu(Path(fp), yr) for fp, yr in file_years]
    df = pd.concat(df_list, ignore_index=True)
    df = df.sort_values(["Tahun", EDU_COL, "Bulan"])
    return df

def main():
    file_years = [
        ("data/raw/tpt_education_nasional_2021.csv", 2021),
        ("data/raw/tpt_education_nasional_2022.csv", 2022),
        ("data/raw/tpt_education_nasional_2023.csv", 2023),
        ("data/raw/tpt_education_nasional_2024.csv", 2024),
    ]
    df = merge_edu_panel(file_years)
    out_path = Path("data/processed/tpt_education_panel.csv")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(out_path, index=False)
    print(f"✅ Panel pendidikan disimpan di {out_path} (baris: {len(df)})")

if __name__ == "__main__":
    main()
