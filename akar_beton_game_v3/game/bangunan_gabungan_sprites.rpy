# ============================================================
# AKAR & BETON: NUSANTARA - Loader Gabungan Bangunan (4 Arah)
# Letakkan file ini di: game/bangunan_gabungan_sprites.rpy
# Pastikan PNG berada di:
#   - game/images/bangunan_penunjang/
#   - game/images/bangunan_tinggi/
# ============================================================

init python:
    BANGUNAN_PENUNJANG_LIST = [
        "pos_penjaga",
        "gardu_listrik",
        "filter_air",
        "gudang_logistik",
        "menara_telemetri",
    ]

    BANGUNAN_TINGGI_LIST = [
        "rusun_apartemen",
        "menara_hotel_kantor",
        "supermarket_pasar",
        "ruko_komersial",
        "menara_bank",
    ]

    ARAH_BANGUNAN_GABUNGAN = ["depan", "belakang", "kiri", "kanan"]

    def path_sprite_penunjang(bangunan_id, arah="depan"):
        arah = arah if arah in ARAH_BANGUNAN_GABUNGAN else "depan"
        return f"images/bangunan_penunjang/{bangunan_id}_{arah}.png"

    def path_sprite_bangunan_tinggi(bangunan_id, arah="depan"):
        arah = arah if arah in ARAH_BANGUNAN_GABUNGAN else "depan"
        return f"images/bangunan_tinggi/{bangunan_id}_{arah}.png"
image penunjang pos_penjaga_depan = "images/bangunan_penunjang/pos_penjaga_depan.png"
image penunjang pos_penjaga_belakang = "images/bangunan_penunjang/pos_penjaga_belakang.png"
image penunjang pos_penjaga_kiri = "images/bangunan_penunjang/pos_penjaga_kiri.png"
image penunjang pos_penjaga_kanan = "images/bangunan_penunjang/pos_penjaga_kanan.png"
image penunjang gardu_listrik_depan = "images/bangunan_penunjang/gardu_listrik_depan.png"
image penunjang gardu_listrik_belakang = "images/bangunan_penunjang/gardu_listrik_belakang.png"
image penunjang gardu_listrik_kiri = "images/bangunan_penunjang/gardu_listrik_kiri.png"
image penunjang gardu_listrik_kanan = "images/bangunan_penunjang/gardu_listrik_kanan.png"
image penunjang filter_air_depan = "images/bangunan_penunjang/filter_air_depan.png"
image penunjang filter_air_belakang = "images/bangunan_penunjang/filter_air_belakang.png"
image penunjang filter_air_kiri = "images/bangunan_penunjang/filter_air_kiri.png"
image penunjang filter_air_kanan = "images/bangunan_penunjang/filter_air_kanan.png"
image penunjang gudang_logistik_depan = "images/bangunan_penunjang/gudang_logistik_depan.png"
image penunjang gudang_logistik_belakang = "images/bangunan_penunjang/gudang_logistik_belakang.png"
image penunjang gudang_logistik_kiri = "images/bangunan_penunjang/gudang_logistik_kiri.png"
image penunjang gudang_logistik_kanan = "images/bangunan_penunjang/gudang_logistik_kanan.png"
image penunjang menara_telemetri_depan = "images/bangunan_penunjang/menara_telemetri_depan.png"
image penunjang menara_telemetri_belakang = "images/bangunan_penunjang/menara_telemetri_belakang.png"
image penunjang menara_telemetri_kiri = "images/bangunan_penunjang/menara_telemetri_kiri.png"
image penunjang menara_telemetri_kanan = "images/bangunan_penunjang/menara_telemetri_kanan.png"

image bangunan_tinggi rusun_apartemen_depan = "images/bangunan_tinggi/rusun_apartemen_depan.png"
image bangunan_tinggi rusun_apartemen_belakang = "images/bangunan_tinggi/rusun_apartemen_belakang.png"
image bangunan_tinggi rusun_apartemen_kiri = "images/bangunan_tinggi/rusun_apartemen_kiri.png"
image bangunan_tinggi rusun_apartemen_kanan = "images/bangunan_tinggi/rusun_apartemen_kanan.png"
image bangunan_tinggi menara_hotel_kantor_depan = "images/bangunan_tinggi/menara_hotel_kantor_depan.png"
image bangunan_tinggi menara_hotel_kantor_belakang = "images/bangunan_tinggi/menara_hotel_kantor_belakang.png"
image bangunan_tinggi menara_hotel_kantor_kiri = "images/bangunan_tinggi/menara_hotel_kantor_kiri.png"
image bangunan_tinggi menara_hotel_kantor_kanan = "images/bangunan_tinggi/menara_hotel_kantor_kanan.png"
image bangunan_tinggi supermarket_pasar_depan = "images/bangunan_tinggi/supermarket_pasar_depan.png"
image bangunan_tinggi supermarket_pasar_belakang = "images/bangunan_tinggi/supermarket_pasar_belakang.png"
image bangunan_tinggi supermarket_pasar_kiri = "images/bangunan_tinggi/supermarket_pasar_kiri.png"
image bangunan_tinggi supermarket_pasar_kanan = "images/bangunan_tinggi/supermarket_pasar_kanan.png"
image bangunan_tinggi ruko_komersial_depan = "images/bangunan_tinggi/ruko_komersial_depan.png"
image bangunan_tinggi ruko_komersial_belakang = "images/bangunan_tinggi/ruko_komersial_belakang.png"
image bangunan_tinggi ruko_komersial_kiri = "images/bangunan_tinggi/ruko_komersial_kiri.png"
image bangunan_tinggi ruko_komersial_kanan = "images/bangunan_tinggi/ruko_komersial_kanan.png"
image bangunan_tinggi menara_bank_depan = "images/bangunan_tinggi/menara_bank_depan.png"
image bangunan_tinggi menara_bank_belakang = "images/bangunan_tinggi/menara_bank_belakang.png"
image bangunan_tinggi menara_bank_kiri = "images/bangunan_tinggi/menara_bank_kiri.png"
image bangunan_tinggi menara_bank_kanan = "images/bangunan_tinggi/menara_bank_kanan.png"
