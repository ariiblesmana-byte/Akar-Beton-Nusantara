# ============================================================
# AKAR & BETON: NUSANTARA - Foraging, Tanaman Obat & Filtrasi Air
# Letakkan file ini di: game/foraging_dan_air.rpy
# ============================================================

default air_baku_liter = 4.0
default air_bersih_liter = 20.0
default arang_kayu = 2
default sirih_jambu = 2
default kunyit_jahe = 1
default lidah_buaya = 1
default pegagan_sembung = 1

init python:
    TANAMAN_OBAT = {
        "sirih_jambu":     {"label": "Sirih / Jambu Biji",        "fungsi": "Bilas lecet / luka ringan"},
        "kunyit_jahe":     {"label": "Kunyit / Jahe Liar",        "fungsi": "Meredakan nyeri / menghangatkan tubuh"},
        "lidah_buaya":     {"label": "Lidah Buaya / Jarak Pagar", "fungsi": "Luka bakar ringan"},
        "pegagan_sembung": {"label": "Pegagan / Sembung",         "fungsi": "Pegal / pemulihan ringan"},
        "arang_kayu":      {"label": "Arang Kayu / Batok",        "fungsi": "Darurat racun ringan"},
    }

    METODE_FILTRASI_AIR = {
        "hujan":  {"label": "Air Hujan",       "proses": "Saring + rebus singkat",                 "hasil_pct": 1.00},
        "sungai": {"label": "Sungai / Lereng", "proses": "Sedimentasi -> filter -> rebus",         "hasil_pct": 0.90},
        "rawa":   {"label": "Rawa / Kanal",    "proses": "Karbon aktif / distilasi / rebus berat", "hasil_pct": 0.70},
        "laut":   {"label": "Air Laut",        "proses": "Desalinasi / kondensasi",                "hasil_pct": 0.50},
    }

    def proses_filtrasi_air(sumber="sungai", liter=2.0):
        global air_baku_liter, air_bersih_liter, arang_kayu
        if air_baku_liter < liter:
            return "Air baku tidak cukup."
        if sumber == "rawa" and arang_kayu <= 0:
            return "Butuh Arang Kayu / Karbon untuk menyaring air rawa!"

        info = METODE_FILTRASI_AIR[sumber]
        air_baku_liter -= liter
        if sumber == "rawa":
            arang_kayu -= 1
        dapat = round(liter * info["hasil_pct"], 2)
        air_bersih_liter += dapat
        return f"{info['label']} diproses ({info['proses']}). Mendapat +{dapat} L air bersih."

    def pakai_tanaman_obat(jenis):
        global sirih_jambu, kunyit_jahe, lidah_buaya, pegagan_sembung, arang_kayu
        if jenis == "sirih_jambu" and sirih_jambu > 0:
            sirih_jambu -= 1
            return "Menggunakan Sirih/Jambu Biji untuk membilas lecet."
        elif jenis == "kunyit_jahe" and kunyit_jahe > 0:
            kunyit_jahe -= 1
            return "Menggunakan Kunyit/Jahe Liar untuk meredakan nyeri & menghangatkan."
        elif jenis == "lidah_buaya" and lidah_buaya > 0:
            lidah_buaya -= 1
            return "Menggunakan Lidah Buaya/Jarak Pagar pada luka bakar ringan."
        elif jenis == "pegagan_sembung" and pegagan_sembung > 0:
            pegagan_sembung -= 1
            return "Menggunakan Pegagan/Sembung untuk mengurangi pegal."
        elif jenis == "arang_kayu" and arang_kayu > 0:
            arang_kayu -= 1
            trauma_state.poisoned = False
            return "Menggunakan Arang Kayu untuk penanganan darurat racun ringan."
        return "Stok tanaman obat habis."

label menu_foraging_air:
    menu:
        "Foraging & Air — Air Baku: [air_baku_liter:.1f]L | Air Bersih: [air_bersih_liter:.1f]L | Arang: [arang_kayu]"
        "Filtrasi Air Hujan (2 L)":
            $ msg = proses_filtrasi_air("hujan", 2.0)
            "[msg]"
        "Filtrasi Air Sungai / Lereng (2 L)":
            $ msg = proses_filtrasi_air("sungai", 2.0)
            "[msg]"
        "Filtrasi Air Rawa / Kanal (2 L, butuh 1 arang)":
            $ msg = proses_filtrasi_air("rawa", 2.0)
            "[msg]"
        "Pakai Sirih/Jambu Biji ([sirih_jambu])":
            $ msg = pakai_tanaman_obat("sirih_jambu")
            "[msg]"
        "Pakai Arang Kayu untuk racun ringan ([arang_kayu])":
            $ msg = pakai_tanaman_obat("arang_kayu")
            "[msg]"
        "Kembali":
            return
    jump menu_foraging_air
