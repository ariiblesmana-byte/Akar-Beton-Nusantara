# ============================================================
# AKAR & BETON: NUSANTARA - Contoh Menu Utama (script.rpy)
# Salin label start ini ke game/script.rpy kamu
# ============================================================

label start:
    scene bg black
    "Akar & Beton: Nusantara — Menu Prototipe Ren'Py"

label menu_utama_proto:
    menu:
        "Pilih modul yang ingin diuji:"
        "1. Peta 8x8 km + AI Predator + Fisika Gerak":
            call buka_peta
        "2. Eksplorasi Bebas WASD + HUD Stamina/Bobot":
            call test_eksplorasi
        "3. Demo 13 Animasi ATL Karakter":
            call test_animasi
        "4. Skenario Rescue Gedung Berakar (Lantai 3)":
            call skenario_rescue_lantai3
        "5. Skenario Crossing Pintu Air E4 (Banjir)":
            call skenario_pintu_air_e4
        "6. Utilitas RV, Kebun Greywater & Musim":
            call menu_utilitas_rv
        "Keluar":
            return
    jump menu_utama_proto
