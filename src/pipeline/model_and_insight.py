# -*- coding: utf-8 -*-
"""
Pipeline prediksi TPT dengan LightGBM dan insight dari Granite LLM
"""

import pandas as pd
import lightgbm as lgb
from sklearn.model_selection import train_test_split
from modeling.ai_summarizer import granite_insight

def run_model(df: pd.DataFrame):
    features = ["TPAK_mean", "prop_age_1524", "gender_gap", "urban_gap"]
    target = "TPT_mean"

    # Cek sebelum filtering
    print("📊 Data sebelum filtering:", df.shape)
    print("🚧 Missing values:\n", df[features + [target]].isna().sum())

    df = df.dropna(subset=["TPAK_mean", "TPT_mean"])  # Minimal fitur inti

    X = df[features]
    y = df[target]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    model = lgb.LGBMRegressor()
    model.fit(X_train, y_train)

    score = model.score(X_test, y_test)
    importance = dict(zip(features, model.feature_importances_))

    return model, score, importance

def format_prompt(score, importance_dict):
    importance_text = "\n".join(
        [f"- {feat}: {imp}" for feat, imp in importance_dict.items()]
    )

    prompt = f"""
Saya memiliki hasil prediksi TPT (Tingkat Pengangguran Terbuka) menggunakan model LightGBM.

Skor R² model: {score:.2f}
Feature importance:
{importance_text}

Tolong berikan insight utama dari hasil ini, dan rekomendasi kebijakan jika ada.
"""
    return prompt

def main():
    df = pd.read_csv("data/processed/tpt_tpak_prov_panel.csv")

    # Tambah fitur dummy jika belum ada
    if "prop_age_1524" not in df.columns:
        df["prop_age_1524"] = 0.22  # Estimasi nasional
    if "gender_gap" not in df.columns:
        df["gender_gap"] = 0.85
    if "urban_gap" not in df.columns:
        df["urban_gap"] = 0.42

    model, score, importance = run_model(df)
    prompt = format_prompt(score, importance)
    output = granite_insight(prompt)

    print("\n🧠 Hasil Insight Granite:\n")
    print(output)

    # Opsional: simpan ke file
    with open("data/processed/insight_output.txt", "w", encoding="utf-8") as f:
        f.write(output)
        print("\n📁 Insight disimpan di: data/processed/insight_output.txt")
