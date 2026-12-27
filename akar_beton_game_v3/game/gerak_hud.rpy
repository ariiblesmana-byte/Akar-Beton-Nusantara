# ============================================================
# AKAR & BETON: NUSANTARA - Sistem Gerak WASD & HUD Stamina/Bobot
# Letakkan file ini di: game/gerak_hud.rpy
# Pastikan karakter_animasi.rpy & images/karakter/ sudah ada
# ============================================================

default karakter_aktif = "01_mekanik_bengkel"
default arah_karakter = "depan"
default pos_x = 640
default pos_y = 360

# Status Fisik & Logistik
default stamina = 100.0
default max_stamina = 100.0
default bobot_saat_ini = 12.0   # kg
default kapasitas_bobot = 25.0  # kg

# Status Aksi
default mode_gerak = "jalan"    # jalan | lari | jongkok | merayap

init python:
    DAFTAR_KARAKTER = [
        "01_mekanik_bengkel",
        "02_nakhoda_abk",
        "03_teknisi_aviasi",
        "04_rimbawan",
        "05_nakes_lapangan",
        "06_arsitek_tukang",
    ]

    def rasio_bobot():
        if kapasitas_bobot <= 0:
            return 1.0
        return bobot_saat_ini / kapasitas_bobot

    def zona_bobot():
        r = rasio_bobot() * 100.0
        if r <= 75.0:
            return "HIJAU", "#4CAF50"
        elif r <= 100.0:
            return "KUNING", "#FFC107"
        else:
            return "MERAH", "#F44336"

    def path_sprite_aktif():
        return f"karakter/{karakter_aktif}/{karakter_aktif}_{arah_karakter}.png"

    def ganti_karakter(idx):
        global karakter_aktif
        if 0 <= idx < len(DAFTAR_KARAKTER):
            karakter_aktif = DAFTAR_KARAKTER[idx]

    def gerak_karakter(dx, dy, arah_baru):
        global pos_x, pos_y, arah_karakter, stamina

        arah_karakter = arah_baru
        zona, _ = zona_bobot()

        if zona == "MERAH":
            kecepatan = 6
            biaya_stamina = 2.5
        elif mode_gerak == "lari" and stamina > 5:
            kecepatan = 26 if zona == "HIJAU" else 18
            biaya_stamina = 3.0 if zona == "HIJAU" else 4.5
        elif mode_gerak == "jongkok":
            kecepatan = 10
            biaya_stamina = 0.4
        elif mode_gerak == "merayap":
            kecepatan = 6
            biaya_stamina = 0.8
        else:
            kecepatan = 16 if zona == "HIJAU" else 11
            biaya_stamina = 0.5 if zona == "HIJAU" else 1.2

        pos_x = max(80, min(1200, pos_x + dx * kecepatan))
        pos_y = max(120, min(650, pos_y + dy * kecepatan))
        stamina = max(0.0, stamina - biaya_stamina)

    def pulih_stamina():
        global stamina
        zona, _ = zona_bobot()
        laju = 1.5 if zona == "HIJAU" else (0.8 if zona == "KUNING" else 0.3)
        stamina = min(max_stamina, stamina + laju)

    def ganti_mode(mode_baru):
        global mode_gerak
        mode_gerak = mode_baru

screen hud_survival():
    zorder 50
    $ nama_zona, warna_zona = zona_bobot()

    frame:
        background "#181C20CC"
        xalign 0.02
        yalign 0.03
        padding (14, 10)
        vbox:
            spacing 6
            hbox:
                spacing 10
                text "STAMINA" size 15 color "#E0E0E0" min_width 80
                bar value stamina range max_stamina xsize 180 ysize 14 left_bar "#38BDF8" right_bar "#334155"
                text f"{int(stamina)}%" size 14 color "#E0E0E0"

            hbox:
                spacing 10
                text "BOBOT" size 15 color "#E0E0E0" min_width 80
                bar value min(bobot_saat_ini, kapasitas_bobot) range kapasitas_bobot xsize 180 ysize 14 left_bar warna_zona right_bar "#334155"
                text f"{bobot_saat_ini:.1f}/{kapasitas_bobot:.0f} kg ({nama_zona})" size 14 color warna_zona

            text f"Karakter: {karakter_aktif} | Mode: {mode_gerak.upper()}" size 12 color "#CBD5E1"
            text "WASD/Panah: Gerak • Shift: Lari • C: Jongkok • Z: Merayap • R: Jalan • 1-6: Ganti Profesi" size 11 color "#94A3B8"

screen mode_eksplorasi():
    timer 0.15 repeat True action Function(pulih_stamina)

    key "w" action Function(gerak_karakter, 0, -1, "belakang")
    key "s" action Function(gerak_karakter, 0, 1, "depan")
    key "a" action Function(gerak_karakter, -1, 0, "kiri")
    key "d" action Function(gerak_karakter, 1, 0, "kanan")

    key "K_UP" action Function(gerak_karakter, 0, -1, "belakang")
    key "K_DOWN" action Function(gerak_karakter, 0, 1, "depan")
    key "K_LEFT" action Function(gerak_karakter, -1, 0, "kiri")
    key "K_RIGHT" action Function(gerak_karakter, 1, 0, "kanan")

    key "K_LSHIFT" action Function(ganti_mode, "lari")
    key "K_RSHIFT" action Function(ganti_mode, "lari")
    key "c" action Function(ganti_mode, "jongkok")
    key "z" action Function(ganti_mode, "merayap")
    key "r" action Function(ganti_mode, "jalan")

    key "1" action Function(ganti_karakter, 0)
    key "2" action Function(ganti_karakter, 1)
    key "3" action Function(ganti_karakter, 2)
    key "4" action Function(ganti_karakter, 3)
    key "5" action Function(ganti_karakter, 4)
    key "6" action Function(ganti_karakter, 5)

    frame:
        background "#181C20AA"
        xalign 0.98
        yalign 0.03
        padding (10, 8)
        hbox:
            spacing 8
            textbutton "+2 kg" action SetVariable("bobot_saat_ini", bobot_saat_ini + 2.0)
            textbutton "-2 kg" action SetVariable("bobot_saat_ini", max(0.0, bobot_saat_ini - 2.0))
            textbutton "Selesai" action Return()

    add path_sprite_aktif():
        xpos pos_x
        ypos pos_y
        anchor (0.5, 1.0)
        at (anim_lari(arah_karakter) if mode_gerak == "lari" else
            anim_jalan_jongkok if mode_gerak == "jongkok" else
            anim_merayap(arah_karakter) if mode_gerak == "merayap" else
            anim_jalan(arah_karakter))

label test_eksplorasi:
    scene bg black
    show screen hud_survival
    call screen mode_eksplorasi
    hide screen hud_survival
    "Keluar dari mode eksplorasi."
    return
