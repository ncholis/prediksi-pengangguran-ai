# -*- coding: utf-8 -*-
"""
src/data/merge_gender_region_panel.py

Membentuk panel nasional:
- TPT berdasarkan Jenis Kelamin (Laki-Laki, Perempuan)
- TPT berdasarkan Daerah Tempat Tinggal (Perkotaan, Perdesaan)

Bisa memproses file CSV BPS (2021–2024) yang hanya berisi metadata + 2 baris data.
"""

import pandas as pd
from pathlib import Path
import re

def extract_year(fp: Path) -> int:
    """Ekstrak tahun dari baris ketiga file CSV (biasanya baris metadata BPS)"""
    lines = fp.read_text(encoding='utf-8').splitlines()
    if len(lines) < 3:
        raise ValueError(f"[extract_year] File terlalu pendek: {fp}")
    m = re.search(r'\b(20\d{2}|201\d|2015)\b', lines[2])
    if not m:
        raise ValueError(f"[extract_year] Tidak ditemukan tahun di: {lines[2]}")
    return int(m.group(1))

def load_gender(fp: Path) -> pd.DataFrame:
    """Load file TPT menurut Jenis Kelamin"""
    tahun = extract_year(fp)
    df = pd.read_csv(fp, skiprows=3, header=None, names=["Jenis_Kelamin", "TPT_Persen"])
    df["Jenis_Kelamin"] = df["Jenis_Kelamin"].astype(str).str.strip()
    df = df[df["Jenis_Kelamin"].str.upper().isin(["LAKI - LAKI", "PEREMPUAN"])]
    df["TPT_Persen"] = pd.to_numeric(df["TPT_Persen"].astype(str).str.replace(",", "."), errors="coerce")
    df["Tahun"] = tahun
    return df[["Tahun", "Jenis_Kelamin", "TPT_Persen"]]

def load_urban(fp: Path) -> pd.DataFrame:
    """Load file TPT menurut Daerah Tempat Tinggal (Perkotaan/Perdesaan)"""
    tahun = extract_year(fp)
    df = pd.read_csv(fp, skiprows=3, header=None, names=["Daerah", "TPT_Persen"])
    df["Daerah"] = df["Daerah"].astype(str).str.strip().str.title()
    df = df[df["Daerah"].isin(["Perkotaan", "Perdesaan"])]
    df["TPT_Persen"] = pd.to_numeric(df["TPT_Persen"].astype(str).str.replace(",", "."), errors="coerce")
    df["Tahun"] = tahun
    return df[["Tahun", "Daerah", "TPT_Persen"]]

def main():
    years = [x for x in range(2015, 2025)]
    # Load Gender
    gender_files = [Path(f"data/raw/tpt_gender_nasional_{y}.csv") for y in years]
    gender_df = pd.concat([load_gender(fp) for fp in gender_files], ignore_index=True)

    # Load Urban/Rural
    urban_files = [Path(f"data/raw/tpt_urban_nasional_{y}.csv") for y in years]
    urban_df = pd.concat([load_urban(fp) for fp in urban_files], ignore_index=True)

    # Simpan ke file
    out_g = Path("data/processed/tpt_gender_panel.csv")
    out_u = Path("data/processed/tpt_urban_panel.csv")
    out_g.parent.mkdir(parents=True, exist_ok=True)
    gender_df.to_csv(out_g, index=False)
    urban_df.to_csv(out_u, index=False)

    print(f"✅ TPT gender panel disimpan → {out_g} ({len(gender_df)} baris)")
    print(f"✅ TPT urban panel disimpan  → {out_u} ({len(urban_df)} baris)")

if __name__ == "__main__":
    main()
