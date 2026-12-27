# ============================================================
# AKAR & BETON: NUSANTARA - UI Visual Kabin RV 6 Zona (Ren'Py)
# Letakkan file ini di: game/kabin_rv_ui.rpy
# Terhubung dengan: rv_state, rv_layout, dan key_rack_rv
# ============================================================

default zona_rv_dipilih = "kokpit"
default pesan_ui_rv = "Klik salah satu zona kabin RV untuk melihat detail & aksi cepat."

init python:
    WARNA_ZONA_RV = {
        "kokpit":       "#1E3A5F",
        "zona_basah":   "#0F4C5C",
        "tidur":        "#3B3252",
        "bengkel_mini": "#4A3728",
        "buritan":      "#2D4739",
        "atap":         "#3F4E2E",
    }

    def info_status_zona(zona_key):
        aktif = zona_key in rv_layout.zona_tersedia()
        modul = rv_layout.modul_terpasang.get(zona_key, "Kosong")
        data = ZONA_KABIN_RV.get(zona_key, {"label": zona_key, "tier_min": 1, "fungsi": "-"})
        return {
            "label": data["label"],
            "tier_min": data["tier_min"],
            "fungsi": data["fungsi"],
            "modul": modul,
            "aktif": aktif,
        }

screen rv_kabin_6_zona():
    tag menu_rv
    modal True
    add Solid("#0B1120")

    $ info = info_status_zona(zona_rv_dipilih)
    $ siap_jalan, ket_mesin = rv_state.can_start()

    vbox:
        xpos 28
        ypos 20
        spacing 12

        # HEADER
        hbox:
            spacing 24
            vbox:
                text "DENAH MODULAR KABIN RV — TIER [rv_layout.tier]" size 22 bold True color "#F8FAFC"
                text "Status Mesin: [ket_mesin]" size 13 color ("#4ADE80" if siap_jalan else "#F87171")
            hbox:
                spacing 14
                yalign 0.5
                text "BBM: [rv_state.fuel_pct:.0f]%" size 14 bold True color "#38BDF8"
                text "Aki: [rv_state.battery_v:.1f}V" size 14 bold True color "#FACC15"
                text "Rad: [rv_state.radiator_pct:.0f]%" size 14 bold True color "#FB923C"
                text "Belt: [rv_state.belt_pct:.0f]%" size 14 bold True color "#CBD5E1"
                text "Susp: [rv_state.suspension_pct:.0f]%" size 14 bold True color "#A3E635"

        # AREA UTAMA: DENAH KIRI + INSPEKTOR KANAN
        hbox:
            spacing 22

            # PANEL KIRI: VISUALISASI 2 LAPIS (ATAP + 5 ZONA KABIN)
            frame:
                background "#111827"
                padding (16, 16)
                xsize 740
                ysize 520

                vbox:
                    spacing 14
                    text "LAPISAN ATAP (ENERGI & LOGISTIK)" size 13 bold True color "#94A3B8"

                    # ZONA 6: ATAP
                    button:
                        xsize 706
                        ysize 96
                        background ("#65A30D" if zona_rv_dipilih == "atap" else WARNA_ZONA_RV["atap"])
                        hover_background "#4D7C0F"
                        action [SetVariable("zona_rv_dipilih", "atap"), SetVariable("pesan_ui_rv", "Inspeksi Atap: Solar Panel & Kebun Irigasi Drip")]
                        vbox:
                            xalign 0.5
                            yalign 0.5
                            text "ATAP: SOLAR & KEBUN DRIP" size 15 bold True color "#F8FAFC" xalign 0.5
                            text rv_layout.modul_terpasang.get("atap", "Kosong") size 12 color "#ECFCCB" xalign 0.5

                    null height 4
                    text "LAPISAN KABIN & SASIS (DEPAN -> BELAKANG)" size 13 bold True color "#94A3B8"

                    # BARIS KABIN: KOKPIT | ZONA BASAH & TIDUR | BENGKEL MINI | BURITAN
                    hbox:
                        spacing 10

                        # ZONA 1: KOKPIT
                        button:
                            xsize 145
                            ysize 270
                            background ("#2563EB" if zona_rv_dipilih == "kokpit" else WARNA_ZONA_RV["kokpit"])
                            hover_background "#1D4ED8"
                            action [SetVariable("zona_rv_dipilih", "kokpit"), SetVariable("pesan_ui_rv", "Inspeksi Kokpit: Kemudi, Kunci & Switch Daya")]
                            vbox:
                                xalign 0.5
                                yalign 0.5
                                spacing 6
                                text "1. KOKPIT" size 14 bold True color "#F8FAFC" xalign 0.5
                                text "Kemudi" size 11 color "#DBEAFE" xalign 0.5
                                text "CB Radio" size 11 color "#DBEAFE" xalign 0.5
                                text ("SIAP" if siap_jalan else "CEK!") size 11 bold True color ("#4ADE80" if siap_jalan else "#FCA5A5") xalign 0.5

                        # TENGAH: ZONA BASAH (ATAS) & TIDUR/TRIAGE (BAWAH)
                        vbox:
                            spacing 10

                            # ZONA 2: ZONA BASAH & DAPUR
                            button:
                                xsize 230
                                ysize 130
                                background ("#0891B2" if zona_rv_dipilih == "zona_basah" else WARNA_ZONA_RV["zona_basah"])
                                hover_background "#0E7490"
                                action [SetVariable("zona_rv_dipilih", "zona_basah"), SetVariable("pesan_ui_rv", "Inspeksi Zona Basah: Filter Air & Greywater")]
                                vbox:
                                    xalign 0.5
                                    yalign 0.5
                                    spacing 4
                                    text "2. ZONA BASAH / DAPUR" size 13 bold True color "#F8FAFC" xalign 0.5
                                    text rv_layout.modul_terpasang.get("zona_basah", "Kosong") size 11 color "#CFFAFE" xalign 0.5
                                    text ("Greywater: AMAN" if rv_state.greywater_safe_for_garden else "Greywater: TERCEMAR!") size 11 color ("#86EFAC" if rv_state.greywater_safe_for_garden else "#FCA5A5") xalign 0.5

                            # ZONA 3: TIDUR & TRIAGE
                            button:
                                xsize 230
                                ysize 130
                                background ("#7C3AED" if zona_rv_dipilih == "tidur" else WARNA_ZONA_RV["tidur"])
                                hover_background "#6D28D9"
                                action [SetVariable("zona_rv_dipilih", "tidur"), SetVariable("pesan_ui_rv", "Inspeksi Area Tidur: Ranjang Cadangan & Triage")]
                                vbox:
                                    xalign 0.5
                                    yalign 0.5
                                    spacing 4
                                    text "3. TIDUR & TRIAGE" size 13 bold True color "#F8FAFC" xalign 0.5
                                    text rv_layout.modul_terpasang.get("tidur", "Kosong") size 11 color "#EDE9FE" xalign 0.5
                                    text "Pemulihan Max Stamina" size 11 color "#DDD6FE" xalign 0.5

                        # ZONA 4: BENGKEL MINI & SEKRING
                        button:
                            xsize 160
                            ysize 270
                            background ("#D97706" if zona_rv_dipilih == "bengkel_mini" else WARNA_ZONA_RV["bengkel_mini"])
                            hover_background "#B45309"
                            action [SetVariable("zona_rv_dipilih", "bengkel_mini"), SetVariable("pesan_ui_rv", "Inspeksi Bengkel Mini: Aki, Sekring & Key-Rack")]
                            vbox:
                                xalign 0.5
                                yalign 0.5
                                spacing 6
                                text "4. BENGKEL" size 14 bold True color "#F8FAFC" xalign 0.5
                                text "MINI & SEKRING" size 11 bold True color "#FEF3C7" xalign 0.5
                                text "Key-Rack: [len(key_rack_rv)]" size 11 color "#FDE68A" xalign 0.5
                                text "Aki: [rv_state.battery_v:.1f}V" size 11 color "#FDE68A" xalign 0.5

                        # ZONA 5: BURITAN & RAMP
                        button:
                            xsize 140
                            ysize 270
                            background ("#059669" if zona_rv_dipilih == "buritan" else WARNA_ZONA_RV["buritan"])
                            hover_background "#047857"
                            action [SetVariable("zona_rv_dipilih", "buritan"), SetVariable("pesan_ui_rv", "Inspeksi Buritan: Ramp Tandu & Dock Dinghy")]
                            vbox:
                                xalign 0.5
                                yalign 0.5
                                spacing 6
                                text "5. BURITAN" size 14 bold True color "#F8FAFC" xalign 0.5
                                text "Ramp Evakuasi" size 11 color "#D1FAE5" xalign 0.5
                                text ("Dinghy: ADA" if dock_dinghy_terpasang else "Dinghy: -") size 11 color "#A7F3D0" xalign 0.5

                    text "Catatan: Lampu, kulkas & CB radio menarik daya dari baterai 12V/24V RV." size 11 color "#64748B"

            # PANEL KANAN: DETAIL ZONA & AKSI CEPAT
            frame:
                background "#1E293B"
                padding (16, 16)
                xsize 460
                ysize 520

                vbox:
                    spacing 10
                    text info["label"] size 19 bold True color "#F8FAFC"
                    text "Status: [ 'AKTIF' if info['aktif'] else 'TERKUNCI (Tier Min ' + str(info['tier_min']) + ')' ]" size 12 bold True color ("#4ADE80" if info["aktif"] else "#F87171")
                    text "Modul: [info['modul']]" size 13 color "#E2E8F0"
                    text "Fungsi: [info['fungsi']]" size 13 color "#94A3B8"

                    null height 6
                    text "AKSI CEPAT ZONA" size 13 bold True color "#38BDF8"

                    if zona_rv_dipilih == "kokpit":
                        textbutton "Cek Kesiapan Starter RV" action SetVariable("pesan_ui_rv", rv_state.can_start()[1])
                        textbutton "Buka Peta 8x8 km" action [Hide("rv_kabin_6_zona"), Jump("buka_peta")]

                    elif zona_rv_dipilih == "zona_basah":
                        textbutton "Buka Menu Foraging & Filtrasi Air" action [Hide("rv_kabin_6_zona"), Jump("menu_foraging_air")]
                        textbutton "Buka Menu Utilitas & Kebun" action [Hide("rv_kabin_6_zona"), Jump("menu_utilitas_rv")]

                    elif zona_rv_dipilih == "tidur":
                        textbutton "Istirahat di Ranjang (Pulihkan Stamina 100%)" action [SetField(player_state, "stamina", player_state.max_stamina), SetVariable("pesan_ui_rv", "Stamina & fokus pulih di ranjang RV.")]
                        textbutton "Buka Akses Kunci & Medis Lanjut" action [Hide("rv_kabin_6_zona"), Jump("menu_kunci_dan_medis")]

                    elif zona_rv_dipilih == "bengkel_mini":
                        textbutton "Buka Bengkel Mini & Perbaikan RV" action [Hide("rv_kabin_6_zona"), Jump("menu_bengkel_rv")]
                        textbutton "Charge Aki (+6V)" action [Function(perbaiki_aki), SetVariable("pesan_ui_rv", "Aki di-charge via panel surya/genset.")]

                    elif zona_rv_dipilih == "buritan":
                        textbutton "Bilas Garam Mesin Laut / Dinghy" action [SetVariable("status_bilas_garam_ok", True), SetVariable("pesan_ui_rv", "Mesin laut dibilas air tawar.")]
                        textbutton "Uji Airdrop Co-op" action SetVariable("pesan_ui_rv", rv_layout.cek_airdrop_coop(angin_kencang=(player_state.weather=="rain"), area_terbuka=True)[1])

                    elif zona_rv_dipilih == "atap":
                        textbutton "Upgrade ke Solar 800W + Drip Ganda" action SetVariable("pesan_ui_rv", rv_layout.pasang_modul("atap", "Solar 800W + Drip Ganda")[1])
                        textbutton "Siram Kebun (Greywater Sayur)" action SetVariable("pesan_ui_rv", siram_kebun_greywater("bilasan_sayur"))

                    null height 12
                    frame:
                        background "#0F172A"
                        padding (10, 10)
                        xfill True
                        text pesan_ui_rv size 12 color "#FDE047"

                    null height 12
                    textbutton "Tutup Denah RV" action Return() xalign 1.0

label buka_ui_rv:
    call screen rv_kabin_6_zona
    return
