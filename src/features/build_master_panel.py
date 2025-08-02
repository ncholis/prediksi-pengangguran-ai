# src/features/build_master_panel.py

import pandas as pd
from pathlib import Path

def load_processed(name: str) -> pd.DataFrame:
    return pd.read_csv(Path(f"data/processed/{name}"))

def main():
    print("📦 Memuat dataset...")

    # Dataset utama
    df_main = load_processed("tpt_tpak_prov_panel.csv")

    # Dataset fitur tambahan
    df_gender = load_processed("tpt_gender_panel.csv").pivot(index="Tahun", columns="Jenis_Kelamin", values="TPT_Persen").reset_index()
    df_urban = load_processed("tpt_urban_panel.csv").pivot(index="Tahun", columns="Daerah", values="TPT_Persen").reset_index()
    df_ak     = load_processed("ak_agegroup_panel.csv")
    df_wage_edu = load_processed("wage_sector_education_panel.csv")
    df_wage_age = load_processed("wage_agegroup_sector_panel.csv")

    print("✅ Menggabungkan fitur gender dan urban...")
    df_feat = df_gender.merge(df_urban, on="Tahun", how="outer")
    df_feat = df_feat.rename(columns={
        "Laki-Laki": "TPT_Laki",
        "Perempuan": "TPT_Perempuan",
        "Perkotaan": "TPT_Perkotaan",
        "Perdesaan": "TPT_Perdesaan"
    })

    print("✅ Menambahkan fitur AK proporsi usia muda...")
    df_ak_20_24 = df_ak[df_ak['Kelompok_Umur'] == '20-24']
    df_feat = df_feat.merge(
        df_ak_20_24[['Tahun', 'Pct_Bekerja_AK']],
        on="Tahun", how="left"
    ).rename(columns={"Pct_Bekerja_AK": "AK_20_24_pct"})

    print("✅ Menambahkan fitur Upah berdasarkan pendidikan...")
    df_wage_edu = df_wage_edu.rename(columns={
        "Pendidikan": "Tingkat_Pendidikan",
        "Upah_Rata": "Rata2_Upah"
    })
    df_wage_edu = df_wage_edu.groupby(['Tahun', 'Tingkat_Pendidikan'])['Rata2_Upah'].mean().unstack().reset_index()
    df_wage_edu = df_wage_edu.rename(columns=lambda x: f"Upah_{x}" if x != "Tahun" else x)
    df_feat = df_feat.merge(df_wage_edu, on="Tahun", how="left")

    print("✅ Menambahkan fitur Upah berdasarkan umur...")
    df_wage_age = df_wage_age.rename(columns={
        "Kelompok_Umur": "Kelompok_Umur",
        "Upah_Rata": "Rata2_Upah"
    })
    df_wage_age = df_wage_age.groupby(['Tahun', 'Kelompok_Umur'])['Rata2_Upah'].mean().unstack().reset_index()
    df_wage_age = df_wage_age.rename(columns=lambda x: f"Upah_Umur_{x}" if x != "Tahun" else x)
    df_feat = df_feat.merge(df_wage_age, on="Tahun", how="left")

    print("🔗 Gabung ke panel provinsi...")
    df_final = df_main.merge(df_feat, on="Tahun", how="left")

    out_path = Path("data/processed/master_panel.csv")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    df_final.to_csv(out_path, index=False)

    print(f"✅ Dataset final disimpan ke → {out_path}")
    print(f"🔍 Jumlah baris: {len(df_final)} | Jumlah kolom: {len(df_final.columns)}")

if __name__ == "__main__":
    main()
