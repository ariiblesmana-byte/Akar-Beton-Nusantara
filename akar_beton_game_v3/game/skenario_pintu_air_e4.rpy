# ============================================================
# AKAR & BETON: NUSANTARA - Skenario Crossing Pintu Air E4 (Banjir)
# Letakkan file ini di: game/skenario_pintu_air_e4.rpy
# ============================================================

default e4_sudah_lewat = False

label skenario_pintu_air_e4:
    scene bg black
    "Chokepoint Navigasi: Jembatan / Pintu Air E4 (Sektor D — Muara & Bakau)"
    "Ini satu-satunya jalur darat-ke-rawa yang stabil untuk RV. Saat banjir bandang, risiko hydro-lock & buaya meningkat."

    $ player_state.grid_pos = (4, 3)  # E4
    $ player_state.surface = "water"
    $ player_state.weather = "rain"

    menu:
        "Pilih tindakan sebelum menyeberang E4:"
        "Cek kedalaman air & mesin RV dulu (Montir)":
            $ rv_state.tick_travel(distance_km=0.5, flooded=True)
            "Air cukup dalam. Risiko korosi banjir aktif — wajib flush mesin setelah menyeberang."
        "Terobos cepat dengan RV (berisiko hydro-lock)":
            $ rv_state.tick_travel(distance_km=1.0, flooded=True)
            $ rv_state.filter_clean = False
            "Air masuk ke intake! Filter BBM/water separator perlu dibersihkan."
        "Tunggu hujan reda & gunakan flare untuk cek buaya":
            $ player_state.weather = "clear"
            $ use_deterrent("flare")
            "Visibilitas membaik. Buaya muara menjauh dari dermaga pintu air."

    menu:
        "Setelah sampai di seberang (Sektor D):"
        "Flush mesin & bersihkan filter RV":
            $ rv_state.flush_after_flood()
            "RV kembali aman dari korosi banjir."
        "Lanjut jalan tanpa flush":
            "Peringatan: RV masih berisiko macet akibat korosi internal."

    $ e4_sudah_lewat = True
    return
