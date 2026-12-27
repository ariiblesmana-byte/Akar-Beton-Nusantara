# ============================================================
# AKAR & BETON: NUSANTARA - Perbaikan Komponen RV & Crafting
# Letakkan file ini di: game/crafting_perbaikan_rv.rpy
# ============================================================

default stok_bbm_liter = 15.0
default stok_air_radiator = 6.0
default stok_sparepart = 4
default punya_kunci_pas = True

init python:
    def perbaiki_aki():
        rv_state.battery_v = min(24.0, rv_state.battery_v + 6.0)
        return f"Aki di-charge via panel surya/genset. Tegangan sekarang: {rv_state.battery_v:.1f}V"

    def isi_bbm_dan_filter():
        global stok_bbm_liter, stok_sparepart
        if stok_bbm_liter < 5.0:
            return "Stok BBM segar tidak cukup (butuh minimal 5 L)."
        stok_bbm_liter -= 5.0
        rv_state.fuel_pct = min(100.0, rv_state.fuel_pct + 20.0)
        if not rv_state.filter_clean and stok_sparepart > 0:
            stok_sparepart -= 1
            rv_state.filter_clean = True
            return f"BBM ditambah (+20%) & filter/water separator diganti. BBM: {rv_state.fuel_pct:.0f}%"
        return f"BBM ditambah (+20%). BBM: {rv_state.fuel_pct:.0f}%"

    def servis_radiator():
        global stok_air_radiator
        if stok_air_radiator < 2.0:
            return "Air bersih untuk radiator tidak cukup (butuh 2 L)."
        stok_air_radiator -= 2.0
        rv_state.radiator_pct = min(100.0, rv_state.radiator_pct + 30.0)
        return f"Kisi radiator dibersihkan & ditambah air. Kondisi: {rv_state.radiator_pct:.0f}%"

    def ganti_belt_atau_suspensi(bagian="belt"):
        global stok_sparepart
        if not punya_kunci_pas:
            return "Butuh set kunci pas/sok untuk perbaikan ini."
        if stok_sparepart <= 0:
            return "Sparepart tidak cukup."
        stok_sparepart -= 1
        if bagian == "belt":
            rv_state.belt_pct = 100.0
            return "Belt & selang diganti/di-tension ulang (100%)."
        rv_state.suspension_pct = 100.0
        return "Suspensi/ban ditambal & alignment selesai (100%)."

label menu_bengkel_rv:
    menu:
        "Bengkel Mini RV — BBM: [rv_state.fuel_pct:.0f]% | Aki: [rv_state.battery_v:.0f}V | Rad: [rv_state.radiator_pct:.0f}% | Belt: [rv_state.belt_pct:.0f}% | Susp: [rv_state.suspension_pct:.0f]%"
        "Charge Aki via Panel Surya / Genset":
            $ msg = perbaiki_aki()
            "[msg]"
        "Siphon BBM Segar (+20%) & Cek Filter (Stok BBM: [stok_bbm_liter:.0f]L)":
            $ msg = isi_bbm_dan_filter()
            "[msg]"
        "Bersihkan Kisi & Tambah Air Radiator (Stok: [stok_air_radiator:.0f]L)":
            $ msg = servis_radiator()
            "[msg]"
        "Tension / Ganti Belt & Selang (1 sparepart, sisa: [stok_sparepart])":
            $ msg = ganti_belt_atau_suspensi("belt")
            "[msg]"
        "Tambal Ban & Alignment Suspensi (1 sparepart, sisa: [stok_sparepart])":
            $ msg = ganti_belt_atau_suspensi("suspensi")
            "[msg]"
        "Flush Mesin Pasca-Banjir":
            $ rv_state.flush_after_flood()
            "Mesin RV di-flush. Risiko korosi banjir dibersihkan."
        "Kembali":
            return
    jump menu_bengkel_rv
