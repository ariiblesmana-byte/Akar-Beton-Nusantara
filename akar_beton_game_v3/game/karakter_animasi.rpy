# ============================================================
# AKAR & BETON: NUSANTARA - Sistem Animasi 13 Aksi (Ren'Py ATL)
# Letakkan file ini di folder: game/karakter_animasi.rpy
# Ekstrak karakter.zip ke:    game/images/karakter/
# ============================================================

init python:
    DAFTAR_KARAKTER = [
        "01_mekanik_bengkel",
        "02_nakhoda_abk",
        "03_teknisi_aviasi",
        "04_rimbawan",
        "05_nakes_lapangan",
        "06_arsitek_tukang",
    ]
    DAFTAR_ARAH = ["depan", "belakang", "kiri", "kanan"]

transform anim_jalan(arah="kanan", durasi=0.35):
    parallel:
        block:
            yoffset 0
            easein durasi yoffset -8
            easeout durasi yoffset 0
            repeat
    parallel:
        block:
            xzoom 1.0
            rotate (2 if arah == "kanan" else (-2 if arah == "kiri" else 0))
            linear durasi rotate 0
            linear durasi rotate (-2 if arah == "kanan" else (2 if arah == "kiri" else 0))
            repeat

transform anim_lari(arah="kanan", durasi=0.18):
    anchor (0.5, 1.0)
    rotate (10 if arah == "kanan" else (-10 if arah == "kiri" else 0))
    parallel:
        block:
            yoffset 0
            easein durasi yoffset -18
            easeout durasi yoffset 0
            repeat
    parallel:
        block:
            yzoom 0.94
            linear durasi yzoom 1.04
            repeat

transform anim_lompat(tinggi=90):
    anchor (0.5, 1.0)
    yzoom 0.85 yoffset 0
    easein 0.12 yzoom 1.12 yoffset -tinggi
    easeout 0.28 yzoom 0.88 yoffset 0
    ease 0.1 yzoom 1.0

transform anim_jongkok:
    anchor (0.5, 1.0)
    ease 0.15 yzoom 0.72 xzoom 1.06 yoffset 12

transform anim_jalan_jongkok(durasi=0.45):
    anchor (0.5, 1.0)
    yzoom 0.72 xzoom 1.06
    block:
        yoffset 12
        easein durasi yoffset 6
        easeout durasi yoffset 12
        repeat

transform anim_merayap(arah="kanan"):
    anchor (0.5, 1.0)
    rotate (58 if arah == "kanan" else (-58 if arah == "kiri" else 0))
    yzoom 0.55 yoffset 26
    block:
        xoffset 0
        easein 0.4 xoffset (10 if arah == "kanan" else (-10 if arah == "kiri" else 0))
        easeout 0.4 xoffset 0
        repeat

transform anim_manjat_pagar:
    anchor (0.5, 1.0)
    yoffset 0
    block:
        easein 0.22 yoffset -30 rotate 4
        easein 0.22 yoffset -60 rotate -4
        easein 0.22 yoffset -90 rotate 4
        pause 0.2
        easeout 0.3 yoffset 0 rotate 0
        repeat

transform anim_naik_tangga(langkah=4):
    anchor (0.5, 1.0)
    block:
        yoffset 0 xoffset -4
        linear 0.25 yoffset -22 xoffset 4
        linear 0.25 yoffset -44 xoffset -4
        linear 0.25 yoffset -66 xoffset 4
        linear 0.25 yoffset -88 xoffset 0
        pause 0.4
        linear 0.1 yoffset 0
        repeat

transform anim_mengemudi(skala_getar=2):
    anchor (0.5, 1.0)
    yzoom 0.78
    block:
        yoffset 0 rotate 0
        linear 0.07 yoffset -skala_getar rotate 0.6
        linear 0.07 yoffset skala_getar rotate -0.6
        repeat

transform anim_mancing(arah="kanan"):
    anchor (0.5, 1.0)
    block:
        rotate 0
        easein 0.2 rotate (-10 if arah == "kanan" else 10)
        easeout 0.15 rotate (12 if arah == "kanan" else -12)
        pause 1.6
        easein 0.15 rotate (-14 if arah == "kanan" else 14) yoffset -6
        easeout 0.25 rotate 0 yoffset 0
        pause 0.6
        repeat

transform anim_ambil_benda(arah="kanan"):
    anchor (0.5, 1.0)
    easein 0.18 xoffset (18 if arah == "kanan" else (-18 if arah == "kiri" else 0)) rotate (8 if arah == "kanan" else (-8 if arah == "kiri" else 0))
    pause 0.25
    easeout 0.22 xoffset 0 rotate 0

transform anim_kerja_bawah:
    anchor (0.5, 1.0)
    ease 0.2 yzoom 0.68 yoffset 18
    block:
        rotate 5 yoffset 20
        linear 0.25 rotate -5 yoffset 16
        repeat

transform anim_pakai_tubuh:
    anchor (0.5, 1.0)
    block:
        yoffset 0 scale 1.0
        easein 0.22 yoffset -5 scale 1.03
        easeout 0.22 yoffset 0 scale 1.0
        repeat

transform anim_interaksi_benda(arah="kanan"):
    anchor (0.5, 1.0)
    easein 0.15 xoffset (14 if arah == "kanan" else (-14 if arah == "kiri" else 0))
    pause 0.2
    easein 0.12 xoffset (6 if arah == "kanan" else (-6 if arah == "kiri" else 0))
    easeout 0.2 xoffset 0

label test_animasi:
    scene bg black

    show expression "karakter/01_mekanik_bengkel/01_mekanik_bengkel_kanan.png" as mc at center, anim_jalan("kanan")
    "1. Berjalan (kanan)"

    show expression "karakter/01_mekanik_bengkel/01_mekanik_bengkel_kanan.png" as mc at center, anim_lari("kanan")
    "2. Berlari"

    show expression "karakter/01_mekanik_bengkel/01_mekanik_bengkel_depan.png" as mc at center, anim_lompat
    "3. Lompat"

    show expression "karakter/01_mekanik_bengkel/01_mekanik_bengkel_kanan.png" as mc at center, anim_jalan_jongkok
    "4. Jongkok dan jalan jongkok"

    show expression "karakter/01_mekanik_bengkel/01_mekanik_bengkel_kanan.png" as mc at center, anim_merayap("kanan")
    "5. Merayap"

    show expression "karakter/01_mekanik_bengkel/01_mekanik_bengkel_belakang.png" as mc at center, anim_manjat_pagar
    "6. Manjat pagar"

    show expression "karakter/01_mekanik_bengkel/01_mekanik_bengkel_belakang.png" as mc at center, anim_naik_tangga
    "7. Naik tangga"

    show expression "karakter/01_mekanik_bengkel/01_mekanik_bengkel_depan.png" as mc at center, anim_mengemudi
    "8. Mengemudi"

    show expression "karakter/01_mekanik_bengkel/01_mekanik_bengkel_kanan.png" as mc at center, anim_mancing("kanan")
    "9. Mancing"

    show expression "karakter/01_mekanik_bengkel/01_mekanik_bengkel_kanan.png" as mc at center, anim_ambil_benda("kanan")
    "10. Memakai/mengambil barang pada benda"

    show expression "karakter/01_mekanik_bengkel/01_mekanik_bengkel_depan.png" as mc at center, anim_kerja_bawah
    "11. Menanam / memasang ban / mengambil barang di bawah"

    show expression "karakter/01_mekanik_bengkel/01_mekanik_bengkel_depan.png" as mc at center, anim_pakai_tubuh
    "12. Menggunakan barang pada tubuh"

    show expression "karakter/01_mekanik_bengkel/01_mekanik_bengkel_kanan.png" as mc at center, anim_interaksi_benda("kanan")
    "13. Interaksi pada pintu, pagar, jendela, mobil"

    return
