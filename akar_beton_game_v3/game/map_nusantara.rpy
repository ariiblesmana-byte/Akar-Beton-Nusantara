# ============================================================
# AKAR & BETON: NUSANTARA - Peta Grid 8x8 km (v3 + Predator AI)
# Letakkan file ini di: game/map_nusantara.rpy
# ============================================================

default last_step_info = None
default status_pesan = "Siap menjelajah. Klik sel bersebelahan atau tekan WASD/Panah."
default wants_jog = False
default wants_sprint = False
default last_deterrent = None

init python:
    import random

    COLS = "ABCDEFGH"

    def sector_info(col, row):
        code = f"{COLS[col]}{row + 1}"
        pois = {
            "A3": ("Kawah Belerang", "Sektor A - Hulu & Hutan", "mud"),
            "B2": ("Pos Rimbawan & Menara Api", "Sektor A - Hulu & Hutan", "wet_moss"),
            "B4": ("Mata Air Lereng", "Sektor A - Hulu & Hutan", "wet_moss"),
            "B5": ("Ladang Terasering", "Sektor A - Hulu & Hutan", "mud"),
            "C3": ("Ramp & Dek Tol Layang", "Sektor B - Kota & Tol Layang", "dry_asphalt"),
            "C4": ("Ruko & Bengkel", "Sektor B - Kota & Tol Layang", "dry_asphalt"),
            "D3": ("Mal 4 Lantai", "Sektor B - Kota & Tol Layang", "dry_asphalt"),
            "D4": ("Puskesmas / Klinik", "Sektor B - Kota & Tol Layang", "dry_asphalt"),
            "C6": ("Gudang Baja & Scrapyard", "Sektor C - Industri & Lanud", "dry_asphalt"),
            "D6": ("Garduk Induk", "Sektor C - Industri & Lanud", "dry_asphalt"),
            "D7": ("Depot BBM", "Sektor C - Industri & Lanud", "dry_asphalt"),
            "E7": ("Hanggar & Runway", "Sektor C - Industri & Lanud", "dry_asphalt"),
            "E3": ("Sawah Tenggelam & Pondok", "Sektor D - Muara & Bakau", "water"),
            "E4": ("Pintu Air & Pompa (Chokepoint)", "Sektor D - Muara & Bakau", "mud"),
            "E5": ("Tongkang Kandas", "Sektor D - Muara & Bakau", "mud"),
            "F4": ("Dermaga & Tambak Garam", "Sektor D - Muara & Bakau", "water"),
            "F6": ("Bea Cukai / Kontainer", "Sektor E - Pelabuhan & Selat", "dry_asphalt"),
            "F7": ("Dermaga Kargo", "Sektor E - Pelabuhan & Selat", "dry_asphalt"),
            "G5": ("Mercusuar Pesisir", "Sektor E - Pelabuhan & Selat", "wet_moss"),
            "G6": ("Bangkai Feri / Coaster", "Sektor E - Pelabuhan & Selat", "water"),
            "G2": ("Pantai Kering (Komodo)", "Sektor F - Kepulauan & Karst", "dry_asphalt"),
            "H2": ("Stasiun Cuaca / Radio", "Sektor F - Kepulauan & Karst", "wet_moss"),
            "H3": ("Laguna (Seaplane)", "Sektor F - Kepulauan & Karst", "water"),
            "H4": ("Gua Karst (Base)", "Sektor F - Kepulauan & Karst", "wet_moss"),
        }
        if code in pois:
            name, sector, surf = pois[code]
            return {"code": code, "poi": name, "sector": sector, "surface": surf}

        if col <= 1 and row <= 5:
            return {"code": code, "poi": "Hutan / Lereng", "sector": "Sektor A - Hulu & Hutan", "surface": "wet_moss"}
        elif 2 <= col <= 3 and 1 <= row <= 4:
            return {"code": code, "poi": "Koridor Kota", "sector": "Sektor B - Kota & Tol Layang", "surface": "dry_asphalt"}
        elif 2 <= col <= 4 and row >= 5:
            return {"code": code, "poi": "Area Industri", "sector": "Sektor C - Industri & Lanud", "surface": "dry_asphalt"}
        elif 4 <= col <= 5 and 1 <= row <= 4:
            return {"code": code, "poi": "Muara / Bakau", "sector": "Sektor D - Muara & Bakau", "surface": "mud"}
        elif 5 <= col <= 6 and row >= 4:
            return {"code": code, "poi": "Selat / Pelabuhan", "sector": "Sektor E - Pelabuhan & Selat", "surface": "water"}
        elif col >= 6 and row <= 3:
            return {"code": code, "poi": "Kepulauan / Karst", "sector": "Sektor F - Kepulauan & Karst", "surface": "wet_moss"}
        else:
            return {"code": code, "poi": "Perairan Terbuka", "sector": "Perairan", "surface": "water"}

    def predator_at(col, row):
        return [p for p in predators if p.pos == (col, row)]

    def move_on_map(target_col, target_row):
        global last_step_info, status_pesan, arah_karakter, last_deterrent
        cur_c, cur_r = player_state.grid_pos
        if not (0 <= target_col <= 7 and 0 <= target_row <= 7):
            status_pesan = "Batas peta tercapai."
            return

        dc = target_col - cur_c
        dr = target_row - cur_r
        if abs(dc) + abs(dr) != 1:
            status_pesan = "Hanya bisa bergerak ke 1 sel bersebelahan."
            return

        if dc > 0:
            arah_karakter = "kanan"
        elif dc < 0:
            arah_karakter = "kiri"
        elif dr > 0:
            arah_karakter = "depan"
        else:
            arah_karakter = "belakang"

        info = sector_info(target_col, target_row)
        player_state.surface = info["surface"]
        res = player_state.step_traversal(distance_m=100.0, wants_sprint=wants_sprint, wants_jog=wants_jog)
        player_state.grid_pos = (target_col, target_row)
        last_step_info = res

        rv_state.tick_travel(distance_km=0.1, flooded=(info["surface"] == "water"))
        ai_summary = tick_predators(
            player_state.grid_pos,
            player_state.noise_level,
            player_state.weather,
            has_blood_scent=trauma_state.has_active_bleed(),
            deterrent=last_deterrent,
        )
        last_deterrent = None

        slipped = ""
        if res["slip_chance"] > 0 and random.random() < res["slip_chance"]:
            slipped = " [TERPELESET!]"

        status_pesan = f"{info['code']} ({info['poi']}) | Noise {res['noise']} | {ai_summary}{slipped}"

    def move_dir(dc, dr):
        c, r = player_state.grid_pos
        move_on_map(c + dc, r + dr)

    def use_deterrent(kind):
        global last_deterrent, status_pesan
        last_deterrent = kind
        ai_summary = tick_predators(
            player_state.grid_pos,
            player_state.noise_level,
            player_state.weather,
            has_blood_scent=trauma_state.has_active_bleed(),
            deterrent=kind,
        )
        status_pesan = f"Pengusir {kind.upper()} aktif -> {ai_summary}"

    def set_weather(w):
        global status_pesan
        player_state.weather = w
        status_pesan = f"Cuaca: {w.upper()}"

    def toggle_stance(st):
        global wants_sprint, wants_jog, status_pesan
        wants_sprint = (st == "sprint")
        wants_jog = (st == "jog")
        player_state.stance_override = st if st in ("crouch", "crawl") else None
        player_state.resolve_mode(wants_sprint=wants_sprint, wants_jog=wants_jog)
        status_pesan = f"Mode: {MOVEMENT_MODES[player_state.current_mode]['label']}"

screen map_nusantara_screen():
    key "w" action Function(move_dir, 0, -1)
    key "s" action Function(move_dir, 0, 1)
    key "a" action Function(move_dir, -1, 0)
    key "d" action Function(move_dir, 1, 0)
    key "K_UP" action Function(move_dir, 0, -1)
    key "K_DOWN" action Function(move_dir, 0, 1)
    key "K_LEFT" action Function(move_dir, -1, 0)
    key "K_RIGHT" action Function(move_dir, 1, 0)

    $ cur_c, cur_r = player_state.grid_pos
    $ cur_info = sector_info(cur_c, cur_r)
    $ surf_data = SURFACE_MODIFIERS[player_state.surface]
    $ zone_name = player_state.weight_zone().upper()
    $ zone_col = player_state.weight_zone_color()

    add Solid("#0F172A")

    hbox:
        xpos 24
        ypos 20
        spacing 20

        vbox:
            spacing 6
            text "PETA 8x8 KM + AI PREDATOR — AKAR & BETON: NUSANTARA" size 19 bold True color "#F8FAFC"
            grid 9 9:
                spacing 3
                text "" xsize 28
                for c in range(8):
                    text COLS[c] size 14 bold True color "#94A3B8" xalign 0.5 xsize 62
                for r in range(8):
                    text str(r + 1) size 14 bold True color "#94A3B8" yalign 0.5 xsize 28
                    for c in range(8):
                        $ cell = sector_info(c, r)
                        $ is_here = (c == cur_c and r == cur_r)
                        $ preds = predator_at(c, r)
                        $ bg_col = "#EAB308" if is_here else ("#991B1B" if preds else SURFACE_MODIFIERS[cell["surface"]]["color"])
                        button:
                            xsize 62
                            ysize 54
                            background bg_col
                            hover_background "#38BDF8"
                            padding (2, 2)
                            action Function(move_on_map, c, r)
                            vbox:
                                xalign 0.5
                                yalign 0.5
                                text cell["code"] size 11 bold True color ("#0F172A" if is_here else "#F1F5F9") xalign 0.5
                                if is_here:
                                    text "POS" size 10 bold True color "#0F172A" xalign 0.5
                                elif preds:
                                    text f"P:{len(preds)}" size 10 bold True color "#FCA5A5" xalign 0.5

        frame:
            background "#1E293B"
            xsize 430
            padding (14, 12)
            vbox:
                spacing 6
                text f"Lokasi: {cur_info['code']} — {cur_info['poi']}" size 16 bold True color "#F8FAFC"
                text f"Permukaan: {surf_data['label']} | Cuaca: {player_state.weather.upper()} | Noise: {player_state.noise_level}" size 12 color "#CBD5E1"
                text f"RV: BBM {rv_state.fuel_pct:.0f}% | Aki {rv_state.battery_v:.0f}V | Susp {rv_state.suspension_pct:.0f}%" size 12 color "#93C5FD"

                hbox:
                    spacing 8
                    text "STAMINA" size 12 color "#E2E8F0" min_width 65
                    bar value player_state.stamina range player_state.max_stamina xsize 180 ysize 13 left_bar "#38BDF8" right_bar "#334155"
                    text f"{int(player_state.stamina)}" size 12 color "#E2E8F0"

                hbox:
                    spacing 8
                    text "BOBOT" size 12 color "#E2E8F0" min_width 65
                    bar value min(player_state.carry_weight_ratio, 1.2) range 1.2 xsize 180 ysize 13 left_bar zone_col right_bar "#334155"
                    text f"{int(player_state.carry_weight_ratio*100)}% ({zone_name})" size 12 color zone_col

                text "Mode Gerak:" size 12 bold True color "#E2E8F0"
                hbox:
                    spacing 5
                    textbutton "Crawl" action Function(toggle_stance, "crawl")
                    textbutton "Crouch" action Function(toggle_stance, "crouch")
                    textbutton "Walk" action Function(toggle_stance, "walk")
                    textbutton "Jog" action Function(toggle_stance, "jog")
                    textbutton "Sprint" action Function(toggle_stance, "sprint")

                text "Pengusir Non-Letal & Darah:" size 12 bold True color "#E2E8F0"
                hbox:
                    spacing 5
                    textbutton "Flare" action Function(use_deterrent, "flare")
                    textbutton "Smoke" action Function(use_deterrent, "smoke")
                    textbutton "Decoy" action Function(use_deterrent, "decoy")
                    textbutton ("Darah: ON" if trauma_state.arterial_bleed else "Darah: OFF") action SetField(trauma_state, "arterial_bleed", not trauma_state.arterial_bleed)

                text "Cuaca:" size 12 bold True color "#E2E8F0"
                hbox:
                    spacing 5
                    textbutton "Clear" action Function(set_weather, "clear")
                    textbutton "Rain" action Function(set_weather, "rain")
                    textbutton "Fog" action Function(set_weather, "fog")
                    textbutton "Drought" action Function(set_weather, "drought")

                hbox:
                    spacing 10
                    add path_sprite_aktif() zoom 0.65
                    text status_pesan size 11 color "#FDE047" xmaximum 260

                textbutton "Tutup Peta" action Return() xalign 1.0

label buka_peta:
    call screen map_nusantara_screen
    return
