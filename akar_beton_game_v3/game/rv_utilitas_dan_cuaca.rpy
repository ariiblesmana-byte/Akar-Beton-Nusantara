# ============================================================
# AKAR & BETON: NUSANTARA - Utilitas RV, Kebun & Cuaca
# Letakkan file ini di: game/rv_utilitas_dan_cuaca.rpy
# ============================================================

default hari_in_game = 1
default fase_musim_idx = 0
default air_bersih_liter = 20.0
default greywater_liter = 10.0
default kebun_tumbuh_pct = 35.0

init python:
    DAFTAR_MUSIM = [
        "Puncak Hujan & Angin",
        "Pancaroba / Kabut",
        "Kemarau Kering",
        "Pancaroba Kering / Angin Kencang",
    ]

    def siram_kebun_greywater(jenis_air="bilasan_sayur"):
        global greywater_liter, kebun_tumbuh_pct
        if jenis_air in ("minyak", "darah", "kimia"):
            rv_state.greywater_safe_for_garden = False
            return "DILARANG: Greywater tercemar minyak/darah/kimia tidak boleh dipakai untuk kebun atap RV!"
        if greywater_liter >= 2.0:
            greywater_liter -= 2.0
            kebun_tumbuh_pct = min(100.0, kebun_tumbuh_pct + 12.0)
            rv_state.greywater_safe_for_garden = True
            return f"Irigasi drip berhasil. Pertumbuhan kebun: {kebun_tumbuh_pct:.0f}%"
        return "Greywater tidak cukup."

    def ganti_hari():
        global hari_in_game, fase_musim_idx
        hari_in_game += 1
        if (hari_in_game - 1) % 7 == 0:
            fase_musim_idx = (fase_musim_idx + 1) % len(DAFTAR_MUSIM)
        return f"Hari ke-{hari_in_game} | Musim: {DAFTAR_MUSIM[fase_musim_idx]}"

label menu_utilitas_rv:
    $ musim_aktif = DAFTAR_MUSIM[fase_musim_idx]
    menu:
        "Utilitas RV — Hari [hari_in_game] ([musim_aktif]) | Kebun: [kebun_tumbuh_pct:.0f]%"
        "Siram kebun atap dengan greywater bilasan sayur":
            $ msg = siram_kebun_greywater("bilasan_sayur")
            "[msg]"
        "Coba siram dengan air bekas oli/darah (uji keamanan)":
            $ msg = siram_kebun_greywater("minyak")
            "[msg]"
        "Maju 1 hari in-game (cek pergantian musim per 7 hari)":
            $ msg = ganti_hari()
            "[msg]"
        "Cek kesiapan mesin RV":
            $ siap, ket = rv_state.can_start()
            "[ket]"
        "Kembali":
            return
    jump menu_utilitas_rv
