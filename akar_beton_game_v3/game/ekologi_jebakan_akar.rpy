# ============================================================
# AKAR & BETON: NUSANTARA - Jebakan, Bangkai, Ekologi & Akar
# Letakkan file ini di: game/ekologi_jebakan_akar.rpy
# ============================================================

default integritas_bentang_pct = 85.0
default penyangga_akar_terpasang = False
default bangkai_terkelola = "aman"

init python:
    FAUNA_TAMBAHAN = {
        "rusa_babi": {"label": "Rusa / Babi Hutan", "peran": "Mangsa utama / penanda jalur"},
        "monyet":    {"label": "Monyet / Kera",     "peran": "Alarm suara di kanopi"},
        "elang":     {"label": "Elang / Burung",    "peran": "Pengawas area terbuka"},
        "ular":      {"label": "Ular Sanca/Bisa",   "peran": "Bahaya celah & semak"},
    }

    JEBAKAN_TIPE = {
        "snare":    {"label": "Jerat / Snare",   "target": "Kecil-menengah"},
        "deadfall": {"label": "Deadfall",        "target": "Menengah"},
        "bubu":     {"label": "Bubu / Perangkap",  "target": "Ikan/udang muara"},
        "parit":    {"label": "Parit & Pagar",   "target": "Penghambat perimeter"},
    }

    def potong_akar_struktur(pakai_penyangga=False):
        global integritas_bentang_pct
        if not pakai_penyangga:
            integritas_bentang_pct = max(0.0, integritas_bentang_pct - 25.0)
            return f"PERINGATAN: Rebound beban! Integritas bentang turun ke {integritas_bentang_pct:.0f}%."
        integritas_bentang_pct = max(0.0, integritas_bentang_pct - 5.0)
        return f"Potong akar terkendali dengan penyangga. Integritas bentang: {integritas_bentang_pct:.0f}%."

    def kelola_bangkai(metode="kubur_dalam"):
        global bangkai_terkelola
        if metode == "kubur_dalam":
            bangkai_terkelola = "terkubur_dalam"
            return "Bangkai dikubur dalam; jejak bau ditekan."
        elif metode == "bakar_tuntas":
            bangkai_terkelola = "terbakar"
            return "Bangkai dibakar tuntas (awas asap memancing perhatian)."
        elif metode == "arus_deras":
            bangkai_terkelola = "hanyut"
            return "Bangkai dilepas ke arus deras (risiko buaya di hilir)."
        elif metode == "baiting":
            bangkai_terkelola = "umpan_aktif"
            return "Dipakai sebagai umpan pengalih jauh dari base."
        return "Metode tidak dikenal."

label menu_ekologi_akar:
    menu:
        "Ekologi & Struktur — Bentang: [integritas_bentang_pct:.0f}% | Bangkai: [bangkai_terkelola]"
        "Pasang penyangga & potong akar":
            $ msg = potong_akar_struktur(True)
            "[msg]"
        "Potong akar tanpa penyangga (uji rebound)":
            $ msg = potong_akar_struktur(False)
            "[msg]"
        "Kelola bangkai: Kubur dalam":
            $ msg = kelola_bangkai("kubur_dalam")
            "[msg]"
        "Kelola bangkai: Umpan pengalih (baiting)":
            $ msg = kelola_bangkai("baiting")
            "[msg]"
        "Kembali":
            return
    jump menu_ekologi_akar
