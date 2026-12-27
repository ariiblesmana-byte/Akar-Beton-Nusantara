# ============================================================
# AKAR & BETON: NUSANTARA - Proyeksi Map 8x8 km (2.5D Isometrik & Radar)
# Letakkan file ini di: game/map_proyeksi.rpy
# Terhubung dengan: player_state, predators, rv_state, shared_map_pins, sector_info
# ============================================================

default mode_proyeksi = "iso"          # "iso" (2.5D proyeksi) | "top" (grid datar)
default radius_scent_aktif = True
default radius_noise_aktif = True
default pin_terpilih_proyeksi = None
default pesan_proyeksi = "Klik sel pada proyeksi 8x8 km untuk inspeksi sektor atau pindah (1 sel bersebelahan)."

init python:
    import math

    def proyeksi_iso(col, row, origin_x=560, origin_y=155, tile_w=56, tile_h=28):
        # Proyeksi diamond/isometrik dari koordinat grid (A-H, 1-8)
        sx = origin_x + (col - row) * (tile_w * 0.5)
        sy = origin_y + (col + row) * (tile_h * 0.5)
        return int(sx), int(sy)

    def elevasi_sektor(col, row):
        code = f"ABCDEFGH{row+1}"
        # Estimasi tinggi relatif (meter) untuk efek paralaks/elevasi
        if col <= 1 and row <= 4:
            return 28.0   # Hulu & lereng hutan
        if code in ("C3",):
            return 18.0   # Dek tol layang
        if col >= 6 and row <= 3:
            return 14.0   # Karst & mercusuar
        if col in (4, 5) and row >= 3:
            return 1.5    # Muara / banjir / selat
        return 7.0        # Kota & industri

    def arah_angin_vektor(weather):
        # (dx, dy) arah dorong scent cone
        if weather == "rain":
            return (0.6, 0.8)
        if weather == "drought":
            return (-0.8, 0.5)
        if weather == "fog":
            return (0.3, -0.5)
        return (0.7, 0.3)

    def jarak_grid_km(c1, r1, c2, r2):
        # 1 sel = 1 km
        return round(math.hypot(c2 - c1, r2 - r1), 2)

screen map_proyeksi_screen():
    tag menu_proyeksi
    modal True
    add Solid("#070D19")

    $ cur_c, cur_r = player_state.grid_pos
    $ cur_info = sector_info(cur_c, cur_r)
    $ ax, ay = arah_angin_vektor(player_state.weather)
    $ noise_px = int(min(220, max(28, player_state.noise_level * 120)))

    # Binding gerak cepat WASD / Panah
    key "w" action Function(move_dir, 0, -1)
    key "s" action Function(move_dir, 0, 1)
    key "a" action Function(move_dir, -1, 0)
    key "d" action Function(move_dir, 1, 0)
    key "K_UP" action Function(move_dir, 0, -1)
    key "K_DOWN" action Function(move_dir, 0, 1)
    key "K_LEFT" action Function(move_dir, -1, 0)
    key "K_RIGHT" action Function(move_dir, 1, 0)

    # HEADER
    frame:
        background "#0F172A"
        xalign 0.5
        ypos 12
        xsize 1230
        padding (16, 10)
        hbox:
            spacing 20
            vbox:
                text "PROYEKSI MAP 8x8 KM — AKAR & BETON: NUSANTARA" size 20 bold True color "#F8FAFC"
                text "Posisi: [cur_info['code']] ([cur_info['poi']]) | Elevasi: [elevasi_sektor(cur_c, cur_r):.0f}m | Cuaca: [player_state.weather.upper()] | Noise: [player_state.noise_level]" size 12 color "#94A3B8"
            hbox:
                spacing 8
                yalign 0.5
                textbutton ("Mode: 2.5D Iso" if mode_proyeksi == "iso" else "Mode: Top-Down") action SetVariable("mode_proyeksi", ("top" if mode_proyeksi == "iso" else "iso"))
                textbutton ("Noise Ring: ON" if radius_noise_aktif else "Noise Ring: OFF") action SetVariable("radius_noise_aktif", not radius_noise_aktif)
                textbutton ("Scent Cone: ON" if radius_scent_aktif else "Scent Cone: OFF") action SetVariable("radius_scent_aktif", not radius_scent_aktif)
                textbutton "Tutup" action Return()

    # KANVAS PROYEKSI
    frame:
        background "#0B1324"
        xpos 25
        ypos 84
        xsize 850
        ysize 610
        padding (8, 8)

        if mode_proyeksi == "iso":
            # Render sel dari belakang ke depan (painter's algorithm)
            for r in range(8):
                for c in range(8):
                    $ cell = sector_info(c, r)
                    $ px, py = proyeksi_iso(c, r, origin_x=420, origin_y=115, tile_w=78, tile_h=38)
                    $ elev = elevasi_sektor(c, r)
                    $ py_elev = py - int(elev * 0.55)
                    $ is_here = (c == cur_c and r == cur_r)
                    $ preds = predator_at(c, r)
                    $ pins = [p for p in shared_map_pins if p["grid"] == cell["code"]]
                    $ base_col = "#EAB308" if is_here else ("#991B1B" if preds else SURFACE_MODIFIERS[cell["surface"]]["color"])

                    button:
                        xpos (px - 36)
                        ypos (py_elev - 16)
                        xsize 72
                        ysize 36
                        background base_col
                        hover_background "#38BDF8"
                        padding (1, 1)
                        action Function(move_on_map, c, r)
                        vbox:
                            xalign 0.5
                            yalign 0.5
                            text cell["code"] size 10 bold True color ("#0F172A" if is_here else "#F8FAFC") xalign 0.5
                            if is_here:
                                text "RV/PC" size 8 bold True color "#0F172A" xalign 0.5
                            elif preds:
                                text "P[len(preds)]" size 8 bold True color "#FCA5A5" xalign 0.5
                            elif pins:
                                text "PIN" size 8 bold True color "#FDE047" xalign 0.5

            # Indikator arah angin & radius noise/scent (overlay teks/panel)
            $ pcx, pcy = proyeksi_iso(cur_c, cur_r, origin_x=420, origin_y=115, tile_w=78, tile_h=38)
            $ pcy_e = pcy - int(elevasi_sektor(cur_c, cur_r) * 0.55)
            if radius_noise_aktif:
                frame:
                    background None
                    xpos (pcx - noise_px // 2)
                    ypos (pcy_e - noise_px // 4)
                    xsize noise_px
                    ysize max(24, noise_px // 2)
                    text "" size 1

            frame:
                background "#0F172ACC"
                xpos 14
                ypos 545
                padding (10, 6)
                text "Angin: ([ax:.1f], [ay:.1f])  |  Scent Cone: [ 'DARAH AKTIF' if trauma_state.has_active_bleed() else 'Normal' ]  |  1 Sel = 1 km" size 12 color "#38BDF8"

        else:
            # Mode Top-Down Grid 8x8
            vbox:
                xpos 36
                ypos 28
                spacing 4
                grid 9 9:
                    spacing 3
                    text "" xsize 28
                    for c in range(8):
                        text "ABCDEFGH"[c] size 13 bold True color "#94A3B8" xalign 0.5 xsize 86
                    for r in range(8):
                        text str(r + 1) size 13 bold True color "#94A3B8" yalign 0.5 xsize 28
                        for c in range(8):
                            $ cell = sector_info(c, r)
                            $ is_here = (c == cur_c and r == cur_r)
                            $ preds = predator_at(c, r)
                            $ pins = [p for p in shared_map_pins if p["grid"] == cell["code"]]
                            $ bg = "#EAB308" if is_here else ("#991B1B" if preds else SURFACE_MODIFIERS[cell["surface"]]["color"])
                            button:
                                xsize 86
                                ysize 56
                                background bg
                                hover_background "#38BDF8"
                                padding (2, 2)
                                action Function(move_on_map, c, r)
                                vbox:
                                    xalign 0.5
                                    yalign 0.5
                                    text cell["code"] size 12 bold True color ("#0F172A" if is_here else "#F8FAFC") xalign 0.5
                                    text "[elevasi_sektor(c, r):.0f}m" size 9 color ("#0F172A" if is_here else "#CBD5E1") xalign 0.5
                                    if preds:
                                        text "Predator: [len(preds)]" size 9 bold True color "#FCA5A5" xalign 0.5
                                    elif pins:
                                        text "Pin: [pins[-1]['tag']]" size 9 color "#FDE047" xalign 0.5

    # PANEL TELEMETRI & RADAR PREDATOR
    frame:
        background "#1E293B"
        xpos 890
        ypos 84
        xsize 365
        ysize 610
        padding (14, 14)
        vbox:
            spacing 8
            text "TELEMETRI PROYEKSI" size 16 bold True color "#F8FAFC"
            text "Sektor: [cur_info['sector']]" size 12 color "#94A3B8"
            text "Permukaan: [SURFACE_MODIFIERS[player_state.surface]['label']]" size 12 color "#E2E8F0"
            text "Stamina: [player_state.stamina:.0f]%  |  Bobot: [player_state.weight_zone().upper()]" size 12 color "#E2E8F0"
            text "RV BBM: [rv_state.fuel_pct:.0f]%  |  Aki: [rv_state.battery_v:.1f}V" size 12 color "#93C5FD"

            null height 4
            text "RADAR PREDATOR (JARAK KM)" size 14 bold True color "#FCA5A5"
            viewport:
                ysize 210
                scrollbars "vertical"
                mousewheel True
                vbox:
                    spacing 5
                    for p in predators:
                        $ d_km = jarak_grid_km(cur_c, cur_r, p.pos[0], p.pos[1])
                        $ p_code = "ABCDEFGH"[p.pos[0]] + str(p.pos[1] + 1)
                        frame:
                            background "#0F172A"
                            padding (8, 6)
                            xfill True
                            text "• [p.label] @ [p_code] — [p.state] ([d_km] km)" size 11 color "#F8FAFC"

            null height 4
            text "AKSI TAKTIS" size 14 bold True color "#38BDF8"
            hbox:
                spacing 6
                textbutton "Flare" action Function(use_deterrent, "flare")
                textbutton "Smoke" action Function(use_deterrent, "smoke")
                textbutton "Decoy" action Function(use_deterrent, "decoy")
            hbox:
                spacing 6
                textbutton "Denah RV" action [Hide("map_proyeksi_screen"), Jump("buka_ui_rv")]
                textbutton "Pins & Sync" action [Hide("map_proyeksi_screen"), Jump("buka_ui_pins_sync")]

            frame:
                background "#0F172A"
                padding (8, 8)
                xfill True
                text status_pesan size 11 color "#FDE047"

label buka_proyeksi_map:
    call screen map_proyeksi_screen
    return
