# ============================================================
# AKAR & BETON: NUSANTARA - UI Visual Triage Medis & Evakuasi
# Letakkan file ini di: game/medis_triage_ui.rpy
# Terhubung dengan: trauma_ext, player_state, EVAC_MODES, MEDIS_SLOT_BOBOT
# ============================================================

default bagian_tubuh_dipilih = "tungkai_kaki"
default mode_evak_dipilih = "drag"
default tinggi_ruang_ok = True
default jumlah_kru_coop = 2
default pintu_sedang_dibuka = False
default timer_tourniquet_detik = 0
default pesan_ui_medis = "Pilih bagian tubuh atau mode evakuasi untuk simulasi triage."

init python:
    def status_bleed_label():
        if trauma_ext.arterial_bleed:
            return "AKTIF (Arteri)"
        if trauma_ext.tourniquet_time_sec is not None:
            return f"TERKENDALI (TQ +{int(trauma_ext.tourniquet_time_sec)}s)"
        return "AMAN"

    def simulasi_tick_medis(dt=5.0):
        global timer_tourniquet_detik, pesan_ui_medis
        bergerak_cepat = (player_state.current_mode in ("jog", "sprint"))
        trauma_ext.tick_bleed(dt, moving_fast=bergerak_cepat)
        if trauma_ext.tourniquet_time_sec is not None:
            timer_tourniquet_detik = int(trauma_ext.tourniquet_time_sec)
        pesan_ui_medis = (
            f"Simulasi +{int(dt)}s: Darah kumulatif {trauma_ext.bleed_volume_pct:.1f}% | "
            f"Status: {status_bleed_label()}"
        )

    def pasang_tourniquet_ui():
        global pesan_ui_medis, timer_tourniquet_detik
        trauma_ext.apply_tourniquet(timer_tourniquet_detik)
        player_state.has_leg_injury = True
        pesan_ui_medis = f"Tourniquet terpasang pada detik ke-{timer_tourniquet_detik}. Catat waktu di log!"

    def cek_evakuasi_ui(mode_key):
        global mode_evak_dipilih, pesan_ui_medis
        mode_evak_dipilih = mode_key
        ok, ket = trauma_ext.can_use_evac_mode(
            mode_key,
            ceiling_clearance_ok=tinghi_ruang_ok,
            coop_players=jumlah_kru_coop,
            door_opening=pintu_sedang_dibuka,
        )
        bobot_eff = trauma_ext.effective_evac_weight(
            rekan_kg=68.0,
            gear_kg=14.0,
            terrain_factor=(1.45 if player_state.surface in ("mud", "water") else 1.15),
            tool_assist_kg=(22.0 if mode_key == "litter" else 0.0),
        )
        if not ok:
            pesan_ui_medis = f"GAGAL ({EVAC_MODES[mode_key]['label']}): {ket}"
        else:
            player_state.is_carrying_body = True
            pesan_ui_medis = f"SIAP ({EVAC_MODES[mode_key]['label']}): {ket} | Bobot efektif: {bobot_eff} kg"

screen medis_triage_screen():
    tag menu_medis
    modal True
    add Solid("#0B1120")

    $ bleed_pct = trauma_ext.bleed_volume_pct
    $ bleed_col = "#EF4444" if trauma_ext.arterial_bleed else ("#F59E0B" if bleed_pct >= 50 else "#22C55E")

    vbox:
        xpos 28
        ypos 20
        spacing 12

        # HEADER
        hbox:
            spacing 24
            vbox:
                text "PANEL TRIAGE MEDIS & EVAKUASI — AKAR & BETON" size 22 bold True color "#F8FAFC"
                text "Pendarahan: [status_bleed_label()]  |  Timer TQ: [timer_tourniquet_detik]s  |  Fase Triage: [trauma_ext.triage_phase]/3" size 13 color bleed_col
            hbox:
                spacing 12
                yalign 0.5
                text "Vol Darah: [bleed_pct:.0f]%" size 14 bold True color bleed_col
                text "Kru Co-op: [jumlah_kru_coop]" size 14 bold True color "#38BDF8"

        hbox:
            spacing 22

            # PANEL KIRI: DIAGRAM TUBUH & KONDISI TRAUMA
            frame:
                background "#111827"
                padding (16, 16)
                xsize 680
                ysize 520

                vbox:
                    spacing 10
                    text "PETA TRAUMA TUBUH (KLIK UNTUK INSPEKSI)" size 13 bold True color "#94A3B8"

                    # Kepala
                    button:
                        xsize 220
                        ysize 66
                        xalign 0.5
                        background ("#7C3AED" if bagian_tubuh_dipilih == "kepala" else "#1E293B")
                        hover_background "#6D28D9"
                        action [SetVariable("bagian_tubuh_dipilih", "kepala"), SetVariable("pesan_ui_medis", "Kepala: Cek gegar otak & asfiksia gas.")]
                        vbox:
                            xalign 0.5
                            yalign 0.5
                            text "KEPALA" size 13 bold True color "#F8FAFC" xalign 0.5
                            text ("Gegar: YA" if trauma_ext.concussion else "Gegar: -") size 11 color "#E9D5FF" xalign 0.5

                    # Dada & Bahu
                    button:
                        xsize 320
                        ysize 92
                        xalign 0.5
                        background ("#0284C7" if bagian_tubuh_dipilih == "dada_bahu" else "#1E293B")
                        hover_background "#0369A1"
                        action [SetVariable("bagian_tubuh_dipilih", "dada_bahu"), SetVariable("pesan_ui_medis", "Dada & Bahu: Cek luka bakar, hipotermia & heatstroke.")]
                        vbox:
                            xalign 0.5
                            yalign 0.5
                            text "DADA & BAHU" size 13 bold True color "#F8FAFC" xalign 0.5
                            text "Burn: [trauma_ext.burn_degree]  |  Hipo: [trauma_ext.hypothermia]  |  Heat: [trauma_ext.heatstroke]" size 11 color "#BAE6FD" xalign 0.5

                    # Lengan & Tangan
                    hbox:
                        xalign 0.5
                        spacing 16
                        button:
                            xsize 160
                            ysize 110
                            background ("#D97706" if bagian_tubuh_dipilih == "lengan_kiri" else "#1E293B")
                            hover_background "#B45309"
                            action [SetVariable("bagian_tubuh_dipilih", "lengan_kiri"), SetVariable("pesan_ui_medis", "Lengan Kiri: Cek fungsi grip untuk panjat/vault.")]
                            vbox:
                                xalign 0.5
                                yalign 0.5
                                text "LENGAN KIRI" size 12 bold True color "#F8FAFC" xalign 0.5
                                text "Grip / Vault" size 11 color "#FDE68A" xalign 0.5

                        button:
                            xsize 160
                            ysize 110
                            background ("#D97706" if bagian_tubuh_dipilih == "lengan_kanan" else "#1E293B")
                            hover_background "#B45309"
                            action [SetVariable("bagian_tubuh_dipilih", "lengan_kanan"), SetVariable("pesan_ui_medis", "Lengan Kanan: Cek fungsi triage & kontrol alat.")]
                            vbox:
                                xalign 0.5
                                yalign 0.5
                                text "LENGAN KANAN" size 12 bold True color "#F8FAFC" xalign 0.5
                                text "Triage / Alat" size 11 color "#FDE68A" xalign 0.5

                    # Tungkai & Kaki
                    button:
                        xsize 300
                        ysize 110
                        xalign 0.5
                        background ("#DC2626" if (bagian_tubuh_dipilih == "tungkai_kaki" and trauma_ext.arterial_bleed) else ("#2563EB" if bagian_tubuh_dipilih == "tungkai_kaki" else "#1E293B"))
                        hover_background "#1D4ED8"
                        action [SetVariable("bagian_tubuh_dipilih", "tungkai_kaki"), SetVariable("pesan_ui_medis", "Tungkai & Kaki: Prioritas tourniquet & bidai fraktur.")]
                        vbox:
                            xalign 0.5
                            yalign 0.5
                            text "TUNGKAI & KAKI" size 13 bold True color "#F8FAFC" xalign 0.5
                            text "Fraktur: [trauma_ext.fracture]  |  Bleed: [status_bleed_label()]" size 11 color "#FECACA" xalign 0.5

                    # Bar volume darah kumulatif
                    hbox:
                        spacing 10
                        text "VOL DARAH" size 12 bold True color "#E2E8F0" min_width 90
                        bar value bleed_pct range 100.0 xsize 460 ysize 16 left_bar bleed_col right_bar "#334155"
                        text "[bleed_pct:.0f]%" size 12 color "#E2E8F0"

            # PANEL KANAN: TINDAKAN MEDIS & SIMULASI EVAKUASI
            frame:
                background "#1E293B"
                padding (16, 16)
                xsize 520
                ysize 520

                vbox:
                    spacing 8
                    text "TINDAKAN TRIAGE" size 15 bold True color "#38BDF8"
                    hbox:
                        spacing 8
                        textbutton "Trigger Bleed Arteri" action [SetField(trauma_ext, "arterial_bleed", True), SetVariable("pesan_ui_medis", "Pendarahan arteri aktif!")]
                        textbutton "Pasang Tourniquet" action Function(pasang_tourniquet_ui)
                        textbutton "Sim +10s" action Function(simulasi_tick_medis, 10.0)

                    hbox:
                        spacing 8
                        textbutton ("Fraktur: ON" if trauma_ext.fracture else "Fraktur: OFF") action SetField(trauma_ext, "fracture", not trauma_ext.fracture)
                        textbutton ("Gegar: ON" if trauma_ext.concussion else "Gegar: OFF") action SetField(trauma_ext, "concussion", not trauma_ext.concussion)
                        textbutton "Reset Trauma" action [SetField(trauma_ext, "arterial_bleed", False), SetField(trauma_ext, "bleed_volume_pct", 0.0), SetField(trauma_ext, "tourniquet_time_sec", None), SetField(trauma_ext, "fracture", False), SetField(trauma_ext, "concussion", False)]

                    null height 4
                    text "KONDISI RUANG & KRU" size 15 bold True color "#38BDF8"
                    hbox:
                        spacing 8
                        textbutton ("Clearance Tinggi: YA" if tinggi_ruang_ok else "Clearance Sempit") action SetVariable("tinghi_ruang_ok", not tinggi_ruang_ok)
                        textbutton ("Buka Pintu: YA" if pintu_sedang_dibuka else "Pintu Tutup") action SetVariable("pintu_sedang_dibuka", not pintu_sedang_dibuka)
                        textbutton ("Kru: [jumlah_kru_coop]") action SetVariable("jumlah_kru_coop", (1 if jumlah_kru_coop == 2 else 2))

                    null height 4
                    text "PILIH MODE EVAKUASI" size 15 bold True color "#38BDF8"
                    hbox:
                        spacing 6
                        textbutton "Drag" action Function(cek_evakuasi_ui, "drag")
                        textbutton "Papah" action Function(cek_evakuasi_ui, "papah")
                        textbutton "Fireman" action Function(cek_evakuasi_ui, "fireman")
                        textbutton "Tandu (2P)" action Function(cek_evakuasi_ui, "litter")

                    null height 8
                    frame:
                        background "#0F172A"
                        padding (10, 10)
                        xfill True
                        text pesan_ui_medis size 12 color "#FDE047"

                    null height 10
                    hbox:
                        spacing 10
                        xalign 1.0
                        textbutton "Ke Denah RV" action [Hide("medis_triage_screen"), Jump("buka_ui_rv")]
                        textbutton "Tutup Triage" action Return()

label buka_ui_medis:
    call screen medis_triage_screen
    return
