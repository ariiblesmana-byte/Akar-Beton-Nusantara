# ============================================================
# AKAR & BETON: NUSANTARA - Loader Sprite Kendaraan (4 Arah)
# Letakkan file ini di: game/kendaraan_sprites.rpy
# Pastikan PNG berada di: game/images/kendaraan/
# ============================================================

init python:
    KENDARAAN_LIST = [
        "rv_tier3",
        "pickup_tier2",
        "motor_tier1",
        "catamaran_tier3",
        "ketinting_tier1",
        "seaplane_tier2",
    ]
    ARAH_KENDARAAN = ["depan", "belakang", "kiri", "kanan"]

    def path_sprite_kendaraan(kendaraan_id, arah="depan"):
        arah = arah if arah in ARAH_KENDARAAN else "depan"
        return f"images/kendaraan/{kendaraan_id}_{arah}.png"

image kendaraan rv_tier3_depan = "images/kendaraan/rv_tier3_depan.png"
image kendaraan rv_tier3_belakang = "images/kendaraan/rv_tier3_belakang.png"
image kendaraan rv_tier3_kiri = "images/kendaraan/rv_tier3_kiri.png"
image kendaraan rv_tier3_kanan = "images/kendaraan/rv_tier3_kanan.png"

image kendaraan pickup_tier2_depan = "images/kendaraan/pickup_tier2_depan.png"
image kendaraan pickup_tier2_belakang = "images/kendaraan/pickup_tier2_belakang.png"
image kendaraan pickup_tier2_kiri = "images/kendaraan/pickup_tier2_kiri.png"
image kendaraan pickup_tier2_kanan = "images/kendaraan/pickup_tier2_kanan.png"

image kendaraan motor_tier1_depan = "images/kendaraan/motor_tier1_depan.png"
image kendaraan motor_tier1_belakang = "images/kendaraan/motor_tier1_belakang.png"
image kendaraan motor_tier1_kiri = "images/kendaraan/motor_tier1_kiri.png"
image kendaraan motor_tier1_kanan = "images/kendaraan/motor_tier1_kanan.png"

image kendaraan catamaran_tier3_depan = "images/kendaraan/catamaran_tier3_depan.png"
image kendaraan catamaran_tier3_belakang = "images/kendaraan/catamaran_tier3_belakang.png"
image kendaraan catamaran_tier3_kiri = "images/kendaraan/catamaran_tier3_kiri.png"
image kendaraan catamaran_tier3_kanan = "images/kendaraan/catamaran_tier3_kanan.png"

image kendaraan ketinting_tier1_depan = "images/kendaraan/ketinting_tier1_depan.png"
image kendaraan ketinting_tier1_belakang = "images/kendaraan/ketinting_tier1_belakang.png"
image kendaraan ketinting_tier1_kiri = "images/kendaraan/ketinting_tier1_kiri.png"
image kendaraan ketinting_tier1_kanan = "images/kendaraan/ketinting_tier1_kanan.png"

image kendaraan seaplane_tier2_depan = "images/kendaraan/seaplane_tier2_depan.png"
image kendaraan seaplane_tier2_belakang = "images/kendaraan/seaplane_tier2_belakang.png"
image kendaraan seaplane_tier2_kiri = "images/kendaraan/seaplane_tier2_kiri.png"
image kendaraan seaplane_tier2_kanan = "images/kendaraan/seaplane_tier2_kanan.png"
