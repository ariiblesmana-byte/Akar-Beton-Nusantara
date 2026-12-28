# ============================================================
# AKAR & BETON: NUSANTARA - Loader Sprite Bangunan (4 Arah)
# Letakkan file ini di: game/bangunan_sprites.rpy
# Pastikan PNG berada di: game/images/bangunan/
# ============================================================

init python:
    BANGUNAN_LIST = [
        "menara_api_tier1",
        "puskesmas_tier2",
        "ruko_base_tier3",
        "pintu_air_tier1",
        "gua_camp_tier1",
    ]
    ARAH_BANGUNAN = ["depan", "belakang", "kiri", "kanan"]

    def path_sprite_bangunan(bangunan_id, arah="depan"):
        arah = arah if arah in ARAH_BANGUNAN else "depan"
        return f"images/bangunan/{bangunan_id}_{arah}.png"

image bangunan menara_api_tier1_depan = "images/bangunan/menara_api_tier1_depan.png"
image bangunan menara_api_tier1_belakang = "images/bangunan/menara_api_tier1_belakang.png"
image bangunan menara_api_tier1_kiri = "images/bangunan/menara_api_tier1_kiri.png"
image bangunan menara_api_tier1_kanan = "images/bangunan/menara_api_tier1_kanan.png"

image bangunan puskesmas_tier2_depan = "images/bangunan/puskesmas_tier2_depan.png"
image bangunan puskesmas_tier2_belakang = "images/bangunan/puskesmas_tier2_belakang.png"
image bangunan puskesmas_tier2_kiri = "images/bangunan/puskesmas_tier2_kiri.png"
image bangunan puskesmas_tier2_kanan = "images/bangunan/puskesmas_tier2_kanan.png"

image bangunan ruko_base_tier3_depan = "images/bangunan/ruko_base_tier3_depan.png"
image bangunan ruko_base_tier3_belakang = "images/bangunan/ruko_base_tier3_belakang.png"
image bangunan ruko_base_tier3_kiri = "images/bangunan/ruko_base_tier3_kiri.png"
image bangunan ruko_base_tier3_kanan = "images/bangunan/ruko_base_tier3_kanan.png"

image bangunan pintu_air_tier1_depan = "images/bangunan/pintu_air_tier1_depan.png"
image bangunan pintu_air_tier1_belakang = "images/bangunan/pintu_air_tier1_belakang.png"
image bangunan pintu_air_tier1_kiri = "images/bangunan/pintu_air_tier1_kiri.png"
image bangunan pintu_air_tier1_kanan = "images/bangunan/pintu_air_tier1_kanan.png"

image bangunan gua_camp_tier1_depan = "images/bangunan/gua_camp_tier1_depan.png"
image bangunan gua_camp_tier1_belakang = "images/bangunan/gua_camp_tier1_belakang.png"
image bangunan gua_camp_tier1_kiri = "images/bangunan/gua_camp_tier1_kiri.png"
image bangunan gua_camp_tier1_kanan = "images/bangunan/gua_camp_tier1_kanan.png"
