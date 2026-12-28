# ============================================================
# AKAR & BETON: NUSANTARA - Sistem Penggerak & Pergerakan Kendaraan
# Letakkan file ini di: game/kendaraan_gerak.rpy
# Terhubung dengan: images/kendaraan/*.png, rv_state, player_state, map_nusantara
# ============================================================

default kendaraan_aktif_id = "rv_tier3"
default arah_kendaraan_aktif = "depan"
default kendaraan_pos_x = 640
default kendaraan_pos_y = 360
default kecepatan_kendaraan = 0.0
default sedang_gas = False
default mesin_kendaraan_nyala = True
default mode_kendaraan_peta = False
default pesan_kendaraan = "Gunakan WASD / Panah untuk mengemudi. Ganti kendaraan dengan tombol 1-6."

init python:
    SPEK_KENDARAAN = {
        "rv_tier3": {
            "label": "Tier 3 RV 'Rumah Berjalan'",
            "tipe": "darat",
            "max_speed": 220.0,
            "accel": 140.0,
            "friction": 95.0,
            "fuel_rate": 0.45,
            "permukaan_ok": ("concrete", "asphalt", "dirt", "gravel", "mud"),
            "zoom": 0.42,
        },
        "pickup_tier2": {
            "label": "Tier 2 Tactical Pickup Truck",
            "tipe": "darat",
            "max_speed": 290.0,
            "accel": 210.0,
            "friction": 120.0,
            "fuel_rate": 0.35,
            "permukaan_ok": ("concrete", "asphalt", "dirt", "gravel", "mud"),
            "zoom": 0.42,
        },
        "motor_tier1": {
            "label": "Tier 1 Trail / Rescue Motorcycle",
            "tipe": "darat",
            "max_speed": 340.0,
            "accel": 290.0,
            "friction": 150.0,
            "fuel_rate": 0.16,
            "permukaan_ok": ("concrete", "asphalt", "dirt", "gravel", "mud", "forest"),
            "zoom": 0.38,
        },
        "catamaran_tier3": {
            "label": "Tier 3 River Catamaran / Rescue Boat",
            "tipe": "air",
            "max_speed": 240.0,
            "accel": 130.0,
            "friction": 70.0,
            "fuel_rate": 0.40,
            "permukaan_ok": ("water", "swamp"),
            "zoom": 0.44,
        },
        "ketinting_tier1": {
            "label": "Tier 1 Small Wooden Ketinting Boat",
            "tipe": "air",
            "max_speed": 175.0,
            "accel": 110.0,
            "friction": 65.0,
            "fuel_rate": 0.15,
            "permukaan_ok": ("water", "swamp"),
            "zoom": 0.40,
        },
        "seaplane_tier2": {
            "label": "Tier 2 Bush / Seaplane (Amfibi)",
            "tipe": "udara",
            "max_speed": 460.0,
            "accel": 230.0,
            "friction": 45.0,
            "fuel_rate": 0.70,
            "permukaan_ok": ("water", "concrete", "asphalt", "dirt", "gravel", "mud", "forest", "swamp"),
            "zoom": 0.46,
        },
    }

    def ganti_kendaraan(k_id):
        global kendaraan_aktif_id, kecepatan_kendaraan, pesan_kendaraan
        if k_id in SPEK_KENDARAAN:
            kendaraan_aktif_id = k_id
            kecepatan_kendaraan = 0.0
            pesan_kendaraan = f"Beralih ke {SPEK_KENDARAAN[k_id]['label']} ({SPEK_KENDARAAN[k_id]['tipe'].upper()})."

    def faktor_permukaan_kendaraan(k_id, surface):
        spek = SPEK_KENDARAAN[k_id]
        if surface in spek["permukaan_ok"]:
            if surface == "mud":
                return 0.65
            if surface == "forest":
                return 0.55
            return 1.0
        # Penalti jika salah medan (mis. perahu di aspal / mobil di air dalam)
        if spek["tipe"] == "air":
            return 0.12
        if spek["tipe"] == "darat" and surface == "water":
            return 0.20
        return 0.50

    def gerak_kendaraan_step(dx, dy, dt=0.14):
        global kendaraan_pos_x, kendaraan_pos_y, arah_kendaraan_aktif
        global kecepatan_kendaraan, pesan_kendaraan

        spek = SPEK_KENDARAAN[kendaraan_aktif_id]
        if not mesin_kendaraan_nyala:
            pesan_kendaraan = "Mesin mati. Tekan E / tombol Mesin untuk menyalakan."
            return

        if "rv_state" in globals() and rv_state.fuel_pct <= 0.0:
            kecepatan_kendaraan = 0.0
            pesan_kendaraan = "BBM habis! Isi ulang di bengkel atau gunakan jerigen."
            return

        # Tentukan orientasi sprite 4 arah
        if abs(dx) > abs(dy):
            arah_kendaraan_aktif = "kanan" if dx > 0 else "kiri"
        elif dy != 0:
            arah_kendaraan_aktif = "depan" if dy > 0 else "belakang"

        surface = player_state.surface if "player_state" in globals() else "concrete"
        medan_mult = faktor_permukaan_kendaraan(kendaraan_aktif_id, surface)

        target_speed = spek["max_speed"] * medan_mult
        if kecepatan_kendaraan < target_speed:
            kecepatan_kendaraan = min(target_speed, kecepatan_kendaraan + spek["accel"] * dt)
        else:
            kecepatan_kendaraan = max(target_speed, kecepatan_kendaraan - spek["friction"] * dt)

        jarak = kecepatan_kendaraan * dt
        kendaraan_pos_x = max(120, min(1160, int(kendaraan_pos_x + dx * jarak)))
        kendaraan_pos_y = max(150, min(610, int(kendaraan_pos_y + dy * jarak)))

        # Konsumsi BBM proporsional
        if "rv_state" in globals():
            pakai_bbm = spek["fuel_rate"] * dt * (1.3 if medan_mult < 0.7 else 1.0)
            rv_state.fuel_pct = max(0.0, rv_state.fuel_pct - pakai_bbm)

        # Update grid 8x8 km jika posisi di luar batas zona tengah (opsional)
        pesan_kendaraan = (
            f"{spek['label']} | Arah: {arah_kendaraan_aktif.upper()} | "
            f"Kecepatan: {kecepatan_kendaraan:.0f} u/s | Medan: {surface.upper()} ({medan_mult*100:.0f}%)"
        )

    def deselerasi_kendaraan(dt=0.25):
        global kecepatan_kendaraan
        spek = SPEK_KENDARAAN[kendaraan_aktif_id]
        if kecepatan_kendaraan > 0:
            kecepatan_kendaraan = max(0.0, kecepatan_kendaraan - spek["friction"] * dt)

    def sprite_kendaraan_aktif():
        return f"images/kendaraan/{kendaraan_aktif_id}_{arah_kendaraan_aktif}.png"

screen test_penggerak_kendaraan():
    tag menu_kendaraan
    modal True
    add Solid("#0F172A")

    # Grid latar arena pengujian
    for gx in range(0, 1280, 80):
        add Solid("#1E293B") xpos gx ypos 0 xsize 1 ysize 720
    for gy in range(0, 720, 80):
        add Solid("#1E293B") xpos 0 ypos gy xsize 1280 ysize 1

    # Kontrol keyboard 4 arah + switch kendaraan
    key "w" action Function(gerak_kendaraan_step, 0, -1)
    key "s" action Function(gerak_kendaraan_step, 0, 1)
    key "a" action Function(gerak_kendaraan_step, -1, 0)
    key "d" action Function(gerak_kendaraan_step, 1, 0)
    key "K_UP" action Function(gerak_kendaraan_step, 0, -1)
    key "K_DOWN" action Function(gerak_kendaraan_step, 0, 1)
    key "K_LEFT" action Function(gerak_kendaraan_step, -1, 0)
    key "K_RIGHT" action Function(gerak_kendaraan_step, 1, 0)
    key "e" action SetVariable("mesin_kendaraan_nyala", not mesin_kendaraan_nyala)
    key "1" action Function(ganti_kendaraan, "rv_tier3")
    key "2" action Function(ganti_kendaraan, "pickup_tier2")
    key "3" action Function(ganti_kendaraan, "motor_tier1")
    key "4" action Function(ganti_kendaraan, "catamaran_tier3")
    key "5" action Function(ganti_kendaraan, "ketinting_tier1")
    key "6" action Function(ganti_kendaraan, "seaplane_tier2")

    # Timer deselerasi halus saat tidak ada input
    timer 0.25 repeat True action Function(deselerasi_kendaraan, 0.25)

    $ spek = SPEK_KENDARAAN[kendaraan_aktif_id]
    $ bbm_val = rv_state.fuel_pct if "rv_state" in globals() else 100.0

    # Sprite kendaraan aktif
    add sprite_kendaraan_aktif():
        xpos kendaraan_pos_x
        ypos kendaraan_pos_y
        anchor (0.5, 0.5)
        zoom spek["zoom"]

    # HUD Atas
    frame:
        background "#0B1120E6"
        xpos 20
        ypos 14
        xsize 1240
        padding (14, 10)
        hbox:
            spacing 20
            vbox:
                text "UJI PENGGERAK KENDARAAN — [spek['label']]" size 19 bold True color "#F8FAFC"
                text "Tipe: [spek['tipe'].upper()]  |  Arah: [arah_kendaraan_aktif.upper()]  |  Speed: [kecepatan_kendaraan:.0f]  |  BBM: [bbm_val:.1f]%  |  Mesin: [ 'NYALA' if mesin_kendaraan_nyala else 'MATI' ]" size 12 color "#38BDF8"
            hbox:
                spacing 8
                yalign 0.5
                textbutton ("Matikan Mesin (E)" if mesin_kendaraan_nyala else "Nyalakan Mesin (E)") action SetVariable("mesin_kendaraan_nyala", not mesin_kendaraan_nyala)
                textbutton "Isi BBM 100%" action SetField(rv_state, "fuel_pct", 100.0)
                textbutton "Tutup" action Return()

    # Panel Pilih Kendaraan (Bawah)
    frame:
        background "#0B1120E6"
        xpos 20
        ypos 626
        xsize 1240
        padding (12, 8)
        vbox:
            spacing 6
            hbox:
                spacing 8
                textbutton "1. RV Tier 3" action Function(ganti_kendaraan, "rv_tier3")
                textbutton "2. Pickup Tier 2" action Function(ganti_kendaraan, "pickup_tier2")
                textbutton "3. Motor Tier 1" action Function(ganti_kendaraan, "motor_tier1")
                textbutton "4. Catamaran Tier 3" action Function(ganti_kendaraan, "catamaran_tier3")
                textbutton "5. Ketinting Tier 1" action Function(ganti_kendaraan, "ketinting_tier1")
                textbutton "6. Seaplane Tier 2" action Function(ganti_kendaraan, "seaplane_tier2")
            text pesan_kendaraan size 12 color "#FDE047"

label buka_penggerak_kendaraan:
    call screen test_penggerak_kendaraan
    return
