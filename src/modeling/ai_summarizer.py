# -*- coding: utf-8 -*-
"""
ai_summarizer.py

Memanggil LLM Granite dari Replicate untuk menghasilkan insight otomatis
berdasarkan hasil analisis atau model.
"""

import os
import replicate

from dotenv import load_dotenv
# Load .env file
load_dotenv()

REPLICATE_API_TOKEN = os.getenv("REPLICATE_API_TOKEN")


# Atur API token dari environment variable atau langsung string (kurang disarankan)

if not REPLICATE_API_TOKEN:
    raise ValueError("❌ REPLICATE_API_TOKEN belum diset. Cek environment variable atau .env")

# Inisialisasi Replicate
replicate.Client(api_token=REPLICATE_API_TOKEN)

def granite_insight(prompt_text: str, model_version: str = "ibm-granite/granite-3.3-8b-instruct") -> str:
    """
    Kirim prompt ke model Granite via Replicate dan ambil hasilnya sebagai string
    """
    print("🧠 Mengirim prompt ke Granite...")
    output = replicate.run(
        model_version,
        input={"prompt": prompt_text, "temperature": 0.7, "max_new_tokens": 400}
    )
    result = "".join(output)
    print("✅ Insight diterima.")
    return result

if __name__ == "__main__":
    # Contoh penggunaan
    test_prompt = """
Saya memiliki hasil model prediksi TPT menggunakan data TPAK, kelompok usia muda (15–24), gender gap, dan urban gap.
Berikan insight utama dari pengaruh variabel-variabel tersebut terhadap pengangguran di Indonesia.
"""
    print(granite_insight(test_prompt))
