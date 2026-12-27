# ============================================================
# AKAR & BETON: NUSANTARA - Pengawetan Pangan & Save/Sync Co-op
# Letakkan file ini di: game/pangan_dan_save_coop.rpy
# ============================================================

default stok_dendeng = 3
default stok_fermentasi = 2
default log_sync_coop = []

init python:
    import json

    METODE_PENGAWETAN = {
        "dry_curing": {"label": "Dry Curing (Garam)", "efek": "Tahan lama, menambah haus ringan"},
        "cold_smoke": {"label": "Cold Smoke / Asap",   "efek": "Tahan lama, aroma asap tipis"},
        "dendeng":    {"label": "Dendeng Kering",      "efek": "Ringan di tas, porsi darurat"},
        "fermentasi": {"label": "Fermentasi",          "efek": "Probiotik/kalori, butuh wadah kedap"},
    }

    def buat_snapshot_coop():
        snap = {
            "grid": player_state.grid_code(),
            "stamina": round(player_state.stamina, 1),
            "weight_zone": player_state.weight_zone(),
            "rv_fuel": round(rv_state.fuel_pct, 1),
            "rv_battery": round(rv_state.battery_v, 1),
            "pins_count": len(shared_map_pins) if "shared_map_pins" in globals() else 0,
        }
        teks = json.dumps(snap, ensure_ascii=False)
        log_sync_coop.append(teks)
        return teks

label menu_pangan_save:
    menu:
        "Pangan & Sync — Dendeng: [stok_dendeng] | Fermentasi: [stok_fermentasi] | Snapshot: [len(log_sync_coop)]"
        "Buat snapshot sinkronisasi co-op":
            $ snap = buat_snapshot_coop()
            "Snapshot tersimpan: [snap]"
        "Konsumsi dendeng (hemat bobot, +haus ringan)":
            if stok_dendeng > 0:
                $ stok_dendeng -= 1
                "Dendeng dikonsumsi."
            else:
                "Stok dendeng habis."
        "Kembali":
            return
    jump menu_pangan_save
