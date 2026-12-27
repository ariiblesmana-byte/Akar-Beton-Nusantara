# ============================================================
# AKAR & BETON: NUSANTARA - Menu Utama Terpadu (game/script.rpy)
# Menghubungkan seluruh modul prototipe Ren'Py dalam satu alur
# ============================================================

label start:
    scene bg black
    "Akar & Beton: Nusantara — Prototipe Terpadu Ren'Py"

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
        "7. Foraging, Tanaman Obat & Filtrasi Air":
            call menu_foraging_air
        "8. Bengkel Mini & Perbaikan Komponen RV":
            call menu_bengkel_rv
        "9. Akses Kunci/Bypass & Medis Lanjut":
            call menu_kunci_dan_medis
        "10. Shared Map Pins, Radio & Konfigurasi":
            call menu_pins_config
        "11. Tata Letak Kabin RV Modular & Airdrop":
            call menu_kabin_rv
        "12. Ekologi, Jebakan, Bangkai & Struktur Akar":
            call menu_ekologi_akar
        "13. Pengawetan Pangan & Snapshot Sync Co-op":
            call menu_pangan_save
        "Keluar":
            return
    jump menu_utama_proto
