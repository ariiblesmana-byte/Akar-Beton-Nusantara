# ============================================================
# AKAR & BETON: NUSANTARA - Kendaraan, Degradasi & Utilitas RV
# Letakkan file ini di: game/rv_kendaraan.rpy
# ============================================================

init python:
    VEHICLE_TIERS = {
        "darat": [
            "Tier 1: Motor bebek/matic/trail",
            "Tier 2: MPV/SUV/pick-up",
            "Tier 3: RV Rumah Berjalan (Poros Logistik)",
            "Tier 4: Truk kargo/dump",
        ],
        "laut": [
            "Tier 1: Perahu kayu/ketinting",
            "Tier 2: Speed boat/fiber",
            "Tier 3: Kapal nelayan/catamaran",
            "Tier 4: Feri/coaster restorasi",
        ],
        "udara": [
            "Tier 1: Microlight/gyrocopter",
            "Tier 2: Pesawat latih/bush",
            "Tier 3: Seaplane",
            "Tier 4: Helikopter SAR",
        ],
    }

    class RVState:
        def __init__(self):
            self.tier = 3
            self.has_key = True
            self.battery_v = 24.0          # 12V/24V
            self.fuel_pct = 78.0
            self.filter_clean = True
            self.radiator_pct = 88.0
            self.belt_pct = 85.0
            self.suspension_pct = 82.0
            self.flood_corrosion_risk = False
            self.solar_charging = True
            self.greywater_safe_for_garden = True  # Dilarang jika tercemar minyak/darah/kimia

        def can_start(self):
            if not self.has_key:
                return False, "Butuh kunci fisik atau ignition bypass (memicu suara starter)."
            if self.battery_v < 10.5:
                return False, "Aki lemah — butuh jump-start, panel surya, atau genset."
            if self.fuel_pct <= 0.0:
                return False, "BBM habis — siphon BBM segar atau isi solar terfilter."
            if not self.filter_clean:
                return False, "Filter BBM/water separator tersumbat."
            return True, "RV siap beroperasi."

        def tick_travel(self, distance_km=1.0, flooded=False):
            self.fuel_pct = max(0.0, self.fuel_pct - 3.5 * distance_km)
            self.radiator_pct = max(0.0, self.radiator_pct - 2.0 * distance_km)
            self.belt_pct = max(0.0, self.belt_pct - 1.5 * distance_km)
            self.suspension_pct = max(0.0, self.suspension_pct - (4.5 if flooded else 2.0) * distance_km)
            if flooded:
                self.flood_corrosion_risk = True

        def flush_after_flood(self):
            self.flood_corrosion_risk = False
            self.filter_clean = True

default rv_state = RVState()
