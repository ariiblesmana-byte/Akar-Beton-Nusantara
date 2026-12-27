# ============================================================
# AKAR & BETON: NUSANTARA - Shared Map Pins, HUD Diegetik & Config
# Letakkan file ini di: game/pins_hud_config.rpy
# ============================================================

default shared_map_pins = []   # list of dict: {"grid": "E4", "tag": "banjir", "note": "bottleneck"}
default config_hari_menit = 48
default config_musim_hari = 7
default config_loot_respawn_hari = 14
default config_subtitle_retakan = True
default config_visual_audio_cue = True
default cb_radio_daya_ok = True

init python:
    def tambah_pin_peta(grid_code, tag, note=""):
        shared_map_pins.append({"grid": grid_code.upper(), "tag": tag, "note": note})
        return f"Pin ditambahkan di {grid_code.upper()} [{tag}]."

    def format_radio_message(sender, text, wall_muffled=False, rain_muffled=False, use_cb=False):
        if use_cb and not cb_radio_daya_ok:
            return "[CB RADIO MATI: daya baterai 12V/24V RV tidak tersedia]"
        prefix = "[CB]" if use_cb else "[PROX]"
        mods = []
        if not use_cb and wall_muffled:
            mods.append("teredam dinding")
        if not use_cb and rain_muffled:
            mods.append("teredam hujan")
        suffix = f" ({', '.join(mods)})" if mods else ""
        return f"{prefix} {sender}: {text}{suffix}"

    def respawn_pengganti_aman(rv_bed_available=True, fallback_grid="B2"):
        if rv_bed_available:
            return "Kru pengganti masuk lewat ranjang cadangan RV. Tas/kunci tetap di lokasi jatuh untuk recovery."
        return f"Kru pengganti masuk lewat titik aman profesi di {fallback_grid}. Tas/kunci tetap di lokasi jatuh."

label menu_pins_config:
    menu:
        "Peta Bersama, Audio & Konfigurasi (Hari: [config_hari_menit] mnt | Musim: [config_musim_hari] hr)"
        "Tandai E4 sebagai jalur banjir":
            $ msg = tambah_pin_peta("E4", "banjir", "Jembatan/Pintu Air bottleneck")
            "[msg]"
        "Uji Proximity Voice saat hujan & teredam dinding":
            $ msg = format_radio_message("Nakes", "Tourniquet terpasang!", wall_muffled=True, rain_muffled=True)
            "[msg]"
        "Uji Respawn Pengganti & Recovery Tas":
            $ msg = respawn_pengganti_aman(True)
            "[msg]"
        "Kembali":
            return
    jump menu_pins_config
