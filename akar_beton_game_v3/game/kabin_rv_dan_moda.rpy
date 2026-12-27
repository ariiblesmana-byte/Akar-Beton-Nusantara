# ============================================================
# AKAR & BETON: NUSANTARA - Tata Letak Kabin RV Modular & Multi-Moda
# Letakkan file ini di: game/kabin_rv_dan_moda.rpy
# ============================================================

default dock_dinghy_terpasang = True
default daya_cb_radio_aktif = True
default status_bilas_garam_ok = True

init python:
    ZONA_KABIN_RV = {
        "kokpit":       {"label": "Kokpit & Kontrol",       "tier_min": 1, "fungsi": "Kemudi, GPS/peta, switch daya"},
        "zona_basah":   {"label": "Zona Basah & Dapur",     "tier_min": 2, "fungsi": "Filter air, kompor, greywater"},
        "tidur":        {"label": "Area Tidur & Triage",     "tier_min": 2, "fungsi": "Ranjang cadangan, pemulihan max stamina"},
        "bengkel_mini": {"label": "Bengkel Mini & Sekring",  "tier_min": 3, "fungsi": "Aki 12V/24V, sparepart, key-rack"},
        "buritan":      {"label": "Buritan & Ramp Evakuasi", "tier_min": 3, "fungsi": "Loading korban/tandu, dock dinghy"},
        "atap":         {"label": "Atap (Solar & Kebun)",   "tier_min": 3, "fungsi": "Panel surya, irigasi drip greywater"},
    }

    STATUS_MODA_LAUT_UDARA = {
        "laut_pasang_surut": {"label": "Pasang-Surut Muara", "risiko": "Kandas di tongkang/bakau bila draft terlalu dalam"},
        "laut_hydro_lock":   {"label": "Bilas Garam & Intake", "risiko": "Korosi mesin perahu/speed boat tanpa bilas air tawar"},
        "udara_airdrop":     {"label": "Airdrop Co-op",        "risiko": "Butuh zona landing terbuka & angin tidak kencang"},
    }

    class RVModularLayout:
        def __init__(self, tier=3):
            self.tier = tier
            self.modul_terpasang = {
                "kokpit": "Kemudi Standar",
                "zona_basah": "Filter Dasar + Greywater",
                "tidur": "2 Ranjang Lipat",
                "bengkel_mini": "Panel Sekring + Rack Kunci",
                "buritan": "Ramp Lipat + Mount Tandu",
                "atap": "Solar 400W + Tray Drip",
            }

        def zona_tersedia(self):
            return [k for k, v in ZONA_KABIN_RV.items() if self.tier >= v["tier_min"]]

        def pasang_modul(self, zona, nama_modul):
            if zona not in ZONA_KABIN_RV:
                return False, "Zona kabin tidak dikenal."
            if self.tier < ZONA_KABIN_RV[zona]["tier_min"]:
                return False, f"Butuh RV minimal Tier {ZONA_KABIN_RV[zona]['tier_min']}."
            self.modul_terpasang[zona] = nama_modul
            return True, f"{ZONA_KABIN_RV[zona]['label']} diperbarui: {nama_modul}."

        def cek_airdrop_coop(self, angin_kencang=False, area_terbuka=True):
            if not area_terbuka:
                return False, "Airdrop dibatalkan: kanopi/reruntuhan menghalangi zona drop."
            if angin_kencang:
                return False, "Airdrop meleset: angin kencang menggeser titik pendaratan."
            return True, "Airdrop co-op mendarat di zona aman."

default rv_layout = RVModularLayout(tier=3)

label menu_kabin_rv:
    $ daftar_zona = rv_layout.zona_tersedia()
    menu:
        "Tata Letak RV (Tier [rv_layout.tier]) — Zona Aktif: [len(daftar_zona)]/6 | Dinghy: [dock_dinghy_terpasang]"
        "Upgrade Atap ke Solar 800W + Drip Ganda":
            $ ok, msg = rv_layout.pasang_modul("atap", "Solar 800W + Drip Ganda")
            "[msg]"
        "Cek Airdrop Co-op (Cuaca Saat Ini)":
            $ angin = (player_state.weather == "rain")
            $ ok, msg = rv_layout.cek_airdrop_coop(angin_kencang=angin, area_terbuka=True)
            "[msg]"
        "Bilas Garam Mesin Laut / Dock Dinghy":
            $ status_bilas_garam_ok = True
            "Mesin laut dibilas air tawar. Risiko korosi garam ditekan."
        "Kembali":
            return
    jump menu_kabin_rv
