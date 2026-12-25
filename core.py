import os
import json
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL_NAME = "gemini-3.5-flash-lite"  # Sesuaikan jika di Sprint 1 kamu memakai model lain

SYSTEM_PROMPT = """Kamu adalah asisten sekretaris organisasi/UKM yang bertugas merekap laporan kegiatan.
Ekstrak informasi dari teks laporan ke dalam format JSON murni dengan tepat 4 kunci berikut:
- "kegiatan_divisi": nama kegiatan atau divisi yang melapor (string, isi "Tidak Diketahui" jika tidak disebutkan)
- "progres_utama": ringkasan singkat capaian atau progres utama (string, isi "Tidak Diketahui" jika tidak disebutkan)
- "status_kendala": wajib bernilai "Ada" atau "Tidak Ada"
- "tindak_lanjut": langkah selanjutnya atau solusi yang direncanakan (string, isi "Tidak Diketahui" jika tidak disebutkan)

Kembalikan HANYA objek JSON valid tanpa teks tambahan di luar JSON."""


def rekap_laporan(teks: str) -> dict:
    """Merekap teks laporan kegiatan organisasi/UKM menjadi dict terstruktur."""
    if not API_KEY:
        raise ValueError("GEMINI_API_KEY belum diatur di file .env")

    url = (
        f"https://generativelanguage.googleapis.com/v1beta/models/"
        f"{MODEL_NAME}:generateContent?key={API_KEY}"
    )

    payload = {
        "system_instruction": {
            "parts": [{"text": SYSTEM_PROMPT}]
        },
        "contents": [
            {
                "parts": [{"text": teks}]
            }
        ],
        "generationConfig": {
            "temperature": 0.2,
            "responseMimeType": "application/json",
        },
    }

    response = requests.post(url, json=payload, timeout=30)
    response.raise_for_status()

    data = response.json()
    raw_text = data["candidates"][0]["content"]["parts"][0]["text"]
    hasil = json.loads(raw_text)

    # Pastikan 4 kunci baku selalu ada
    return {
        "kegiatan_divisi": hasil.get("kegiatan_divisi", "Tidak Diketahui"),
        "progres_utama": hasil.get("progres_utama", "Tidak Diketahui"),
        "status_kendala": hasil.get("status_kendala", "Tidak Ada"),
        "tindak_lanjut": hasil.get("tindak_lanjut", "Tidak Diketahui"),
    }


if __name__ == "__main__":
    print("=== Sistem Rekap & Klasifikasi Laporan Kegiatan Organisasi / UKM ===")
    print("Ketik 'keluar' untuk selesai.\n")

    while True:
        teks_input = input("Masukkan teks laporan kegiatan: ").strip()
        if teks_input.lower() == "keluar":
            print("Pengujian selesai.")
            break
        if not teks_input:
            print("Peringatan: teks laporan tidak boleh kosong.\n")
            continue

        try:
            hasil = rekap_laporan(teks_input)
            print(json.dumps(hasil, indent=2, ensure_ascii=False))
            print()
        except Exception as e:
            print(f"Gagal memproses laporan: {e}\n")
