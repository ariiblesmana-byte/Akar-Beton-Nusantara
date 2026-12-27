# ============================================================
# AKAR & BETON: NUSANTARA - Akses Kunci/Bypass & Medis Lanjut
# Letakkan file ini di: game/kunci_dan_medis_lanjut.rpy
# ============================================================

default key_rack_rv = ["kunci_rv_utama"]
default riwayat_bypass_suara = 0

init python:
    import random

    LOKASI_KUNCI_VALID = [
        "glovebox",
        "konsol_tengah",
        "pos_satpam",
        "ruang_nakhoda",
        "logbook_hanggar",
        "saku_pemilik",
        "kontak_jarang",
    ]

    MEDIS_SLOT_BOBOT = {
        "tourniquet": 0.10,
        "kasa_tekan": 0.08,
        "hemostatic_gauze": 0.12,
        "bidai_lipat": 0.25,
        "perban_elastis": 0.12,
        "kayu_bidai": 0.60,
        "suturing_kit": 0.18,
        "burn_dressing": 0.20,
        "thermal_blanket": 0.08,
        "cold_heat_pack": 0.25,
        "oralit_air": 0.85,
        "arang_aktif": 0.15,
        "terpal_tandu": 0.90,
    }

    class KeyAccessSystem:
        def __init__(self):
            self.keys_owned = set(["kunci_rv_utama"])
            self.duplicated_in_safehouse = set()

        def cari_kunci(self, kendaraan_id, lokasi):
            if lokasi not in LOKASI_KUNCI_VALID:
                return False, "Lokasi pencarian tidak valid.", 0.0
            key_id = f"kunci_{kendaraan_id}"
            peluang = 0.70 if lokasi != "kontak_jarang" else 0.15
            if random.random() < peluang:
                self.keys_owned.add(key_id)
                return True, f"Menemukan {key_id} di {lokasi}.", 0.0
            return False, f"Tidak ada kunci di {lokasi}.", 0.0

        def ignition_bypass(self, kendaraan_id, punya_obeng=True, punya_jumper=True):
            global riwayat_bypass_suara
            if not (punya_obeng and punya_jumper):
                return False, "Bypass gagal: butuh obeng & kabel jumper.", 0.0
            key_id = f"kunci_{kendaraan_id}"
            self.keys_owned.add(key_id)
            riwayat_bypass_suara += 1
            # Memicu suara starter/klakson yang memancing predator
            noise_spike = 1.25
            return True, f"Bypass {kendaraan_id} berhasil! Suara starter memancing INVESTIGATE.", noise_spike

        def duplikat_ke_key_rack(self, key_id):
            if key_id in self.keys_owned:
                self.duplicated_in_safehouse.add(key_id)
                if key_id not in key_rack_rv:
                    key_rack_rv.append(key_id)
                return True, f"{key_id} digandakan ke key-rack RV."
            return False, "Belum memiliki kunci asli untuk digandakan."

    class ExtendedTraumaState:
        def __init__(self):
            self.arterial_bleed = False
            self.tourniquet_time_sec = None
            self.bleed_volume_pct = 0.0       # 0..100 (kolaps jika >= 100)
            self.fracture = False
            self.fracture_open = False
            self.concussion = False
            self.hypothermia = False
            self.heatstroke = False
            self.burn_degree = 0              # 0, 1, 2
            self.asphyxia_gas = False
            self.poisoned = False
            self.triage_phase = 0             # 0, 1, 2, 3
            self.locked_in_action = False

        def tick_bleed(self, dt_sec, moving_fast=False):
            if self.arterial_bleed and self.tourniquet_time_sec is None:
                rate = 2.4 if moving_fast else 1.4
                self.bleed_volume_pct = min(100.0, self.bleed_volume_pct + rate * dt_sec)
            elif self.tourniquet_time_sec is not None:
                self.tourniquet_time_sec += dt_sec

        def apply_tourniquet(self, current_sec=0):
            self.arterial_bleed = False
            self.tourniquet_time_sec = current_sec
            self.triage_phase = max(self.triage_phase, 1)

        def effective_evac_weight(self, rekan_kg, gear_kg, terrain_factor=1.2, tool_assist_kg=0.0):
            raw = (rekan_kg + gear_kg) * terrain_factor - tool_assist_kg
            return round(max(0.0, raw), 2)

        def can_use_evac_mode(self, mode, ceiling_clearance_ok=True, coop_players=1, door_opening=False):
            if mode == "litter":
                if door_opening:
                    return False, "Tandu harus diletakkan saat membuka pintu."
                if coop_players < 2:
                    return False, "Tandu membutuhkan 2 pemain."
                if not ceiling_clearance_ok:
                    return False, "Ruang terlalu sempit untuk tandu."
            if mode == "fireman" and not ceiling_clearance_ok:
                return False, "Butuh tinggi ruang (clearance) untuk Fireman's Carry."
            return True, "Mode evakuasi valid."

default key_system = KeyAccessSystem()
default trauma_ext = ExtendedTraumaState()

label menu_kunci_dan_medis:
    menu:
        "Akses Kunci & Medis Lanjut — Bleed: [trauma_ext.bleed_volume_pct:.0f]% | Bypass Noise: [riwayat_bypass_suara]x"
        "Cari kunci RV di glovebox":
            $ ok, msg, spk = key_system.cari_kunci("rv_tier3", "glovebox")
            "[msg]"
        "Ignition bypass kapal ketinting (memicu suara starter)":
            $ ok, msg, spk = key_system.ignition_bypass("ketinting_t1", True, True)
            $ player_state.noise_level = max(player_state.noise_level, spk)
            "[msg]"
        "Simulasi pendarahan arteri 10 detik (tanpa tourniquet)":
            $ trauma_ext.arterial_bleed = True
            $ trauma_ext.tick_bleed(10.0, moving_fast=True)
            "Pendarahan kumulatif: [trauma_ext.bleed_volume_pct:.1f]%."
        "Pasang tourniquet & catat waktu":
            $ trauma_ext.apply_tourniquet(0)
            "Tourniquet terpasang. Timer aktif."
        "Kembali":
            return
    jump menu_kunci_dan_medis
