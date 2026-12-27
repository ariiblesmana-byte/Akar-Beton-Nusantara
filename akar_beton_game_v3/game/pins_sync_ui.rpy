# ============================================================
# AKAR & BETON: NUSANTARA - UI Shared Map Pins, Radio & Sync Co-op
# Letakkan file ini di: game/pins_sync_ui.rpy
# Terhubung dengan: shared_map_pins, log_sync_coop, player_state, rv_state
# ============================================================

default pin_grid_input = "E4"
default pin_tag_dipilih = "banjir"
default pin_catatan_input = "Jembatan / Pintu Air bottleneck"
default pesan_ui_pins = "Pilih grid & tag untuk memasang pin bersama di peta kertas 8x8."
default radio_dinding_teredam = True
default radio_hujan_teredam = False
default pakai_cb_radio = True

init python:
    import json
    import os

    PIN_TAGS = ["banjir", "bahaya", "loot", "base", "kunci", "medis"]

    def tambah_pin_ui():
        global pesan_ui_pins
        code = (pin_grid_input or "D4").strip().upper()
        if len(code) != 2 or code[0] not in "ABCDEFGH" or code[1] not in "12345678":
            pesan_ui_pins = f"Format grid tidak valid: {code}. Gunakan A1-H8."
            return
        shared_map_pins.append({
            "grid": code,
            "tag": pin_tag_dipilih,
            "note": (pin_catatan_input or "").strip(),
        })
        pesan_ui_pins = f"Pin [{pin_tag_dipilih}] ditambahkan di {code}."

    def hapus_pin_terakhir():
        global pesan_ui_pins
        if shared_map_pins:
            removed = shared_map_pins.pop()
            pesan_ui_pins = f"Pin {removed['grid']} [{removed['tag']}] dihapus."
        else:
            pesan_ui_pins = "Belum ada pin untuk dihapus."

    def simpan_snapshot_ke_disk():
        global pesan_ui_pins
        snap = buat_snapshot_coop()
        payload = {
            "latest_snapshot": json.loads(snap),
            "pins": list(shared_map_pins),
            "history_count": len(log_sync_coop),
        }
        try:
            target = os.path.join(config.savedir, "akar_beton_coop_sync.json")
            with open(target, "w", encoding="utf-8") as f:
                json.dump(payload, f, ensure_ascii=False, indent=2)
            pesan_ui_pins = f"Snapshot tersimpan ke {target}."
        except Exception as e:
            pesan_ui_pins = f"Snapshot tercatat di memori (gagal tulis file: {e})."

    def muat_snapshot_dari_disk():
        global pesan_ui_pins
        try:
            target = os.path.join(config.savedir, "akar_beton_coop_sync.json")
            if not os.path.exists(target):
                pesan_ui_pins = "File sync co-op belum ditemukan."
                return
            with open(target, "r", encoding="utf-8") as f:
                data = json.load(f)
            pins_loaded = data.get("pins", [])
            shared_map_pins[:] = pins_loaded
            pesan_ui_pins = f"Memuat {len(pins_loaded)} pin dari snapshot co-op."
        except Exception as e:
            pesan_ui_pins = f"Gagal memuat snapshot: {e}"

screen pins_sync_screen():
    tag menu_pins_sync
    modal True
    add Solid("#0B1120")

    $ radio_preview = format_radio_message(
        "Mekanik",
        "Pintu air E4 naik, siapkan ramp RV.",
        wall_muffled=radio_dinding_teredam,
        rain_muffled=radio_hujan_teredam,
        use_cb=pakai_cb_radio,
    )

    vbox:
        xpos 28
        ypos 20
        spacing 12

        # HEADER
        hbox:
            spacing 24
            vbox:
                text "SHARED MAP PINS, RADIO & SYNC CO-OP" size 22 bold True color "#F8FAFC"
                text "Total Pin: [len(shared_map_pins)]  |  Riwayat Snapshot: [len(log_sync_coop)]" size 13 color "#94A3B8"
            hbox:
                spacing 12
                yalign 0.5
                textbutton "Simpan Sync (.json)" action Function(simpan_snapshot_ke_disk)
                textbutton "Muat Sync (.json)" action Function(muat_snapshot_dari_disk)

        hbox:
            spacing 22

            # PANEL KIRI: MINI GRID 8x8 DENGAN PIN
            frame:
                background "#111827"
                padding (14, 14)
                xsize 640
                ysize 520

                vbox:
                    spacing 8
                    text "PETA PIN BERSAMA (KLIK SEL UNTUK PILIH GRID)" size 13 bold True color "#94A3B8"
                    grid 9 9:
                        spacing 3
                        text "" xsize 26
                        for c in range(8):
                            text "ABCDEFGH"[c] size 13 bold True color "#94A3B8" xalign 0.5 xsize 62
                        for r in range(8):
                            text str(r + 1) size 13 bold True color "#94A3B8" yalign 0.5 xsize 26
                            for c in range(8):
                                $ code = "ABCDEFGH"[c] + str(r + 1)
                                $ cell_pins = [p for p in shared_map_pins if p["grid"] == code]
                                $ is_selected = (pin_grid_input.upper() == code)
                                $ bg = "#2563EB" if is_selected else ("#991B1B" if cell_pins else "#1E293B")
                                button:
                                    xsize 62
                                    ysize 52
                                    background bg
                                    hover_background "#38BDF8"
                                    padding (2, 2)
                                    action SetVariable("pin_grid_input", code)
                                    vbox:
                                        xalign 0.5
                                        yalign 0.5
                                        text code size 11 bold True color "#F8FAFC" xalign 0.5
                                        if cell_pins:
                                            text cell_pins[-1]["tag"][:5] size 9 color "#FDE047" xalign 0.5

            # PANEL KANAN: FORM PIN, DAFTAR PIN & RADIO
            frame:
                background "#1E293B"
                padding (16, 16)
                xsize 560
                ysize 520

                vbox:
                    spacing 8
                    text "TAMBAH PIN MANUAL" size 14 bold True color "#38BDF8"
                    hbox:
                        spacing 8
                        text "Grid:" size 13 color "#E2E8F0" yalign 0.5
                        input value VariableInputValue("pin_grid_input") length 2 pixel_width 70
                        text "Tag:" size 13 color "#E2E8F0" yalign 0.5
                        for t in PIN_TAGS:
                            textbutton t action SetVariable("pin_tag_dipilih", t)

                    hbox:
                        spacing 8
                        text "Catatan:" size 13 color "#E2E8F0" yalign 0.5
                        input value VariableInputValue("pin_catatan_input") length 48 pixel_width 340
                        textbutton "Pasang" action Function(tambah_pin_ui)
                        textbutton "Hapus" action Function(hapus_pin_terakhir)

                    null height 4
                    text "DAFTAR PIN AKTIF" size 14 bold True color "#38BDF8"
                    viewport:
                        ysize 150
                        scrollbars "vertical"
                        mousewheel True
                        vbox:
                            spacing 4
                            if not shared_map_pins:
                                text "Belum ada pin terpasang." size 12 color "#94A3B8"
                            for p in shared_map_pins:
                                text "• [p['grid']] [[p['tag']]] — [p['note']]" size 12 color "#E2E8F0"

                    null height 4
                    text "SIMULASI AUDIO / RADIO KRU" size 14 bold True color "#38BDF8"
                    hbox:
                        spacing 8
                        textbutton ("Mode: CB Radio" if pakai_cb_radio else "Mode: Proximity") action SetVariable("pakai_cb_radio", not pakai_cb_radio)
                        textbutton ("Dinding: ON" if radio_dinding_teredam else "Dinding: OFF") action SetVariable("radio_dinding_teredam", not radio_dinding_teredam)
                        textbutton ("Hujan: ON" if radio_hujan_teredam else "Hujan: OFF") action SetVariable("radio_hujan_teredam", not radio_hujan_teredam)
                        textbutton ("Daya 12V/24V: " + ("OK" if cb_radio_daya_ok else "MATI")) action SetVariable("cb_radio_daya_ok", not cb_radio_daya_ok)

                    frame:
                        background "#0F172A"
                        padding (10, 8)
                        xfill True
                        text radio_preview size 12 color "#93C5FD"

                    frame:
                        background "#0F172A"
                        padding (10, 8)
                        xfill True
                        text pesan_ui_pins size 12 color "#FDE047"

                    hbox:
                        spacing 10
                        xalign 1.0
                        textbutton "Ke Peta 8x8" action [Hide("pins_sync_screen"), Jump("buka_peta")]
                        textbutton "Tutup" action Return()

label buka_ui_pins_sync:
    call screen pins_sync_screen
    return
