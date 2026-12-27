# ============================================================
# AKAR & BETON: NUSANTARA - State Machine Predator & Cuaca
# Letakkan file ini di: game/predator_ai.rpy
# ============================================================

init python:
    import random

    PREDATOR_STATES = ["PATROL", "INVESTIGATE", "STALK", "AMBUSH", "MIGRATE"]

    # Parameter cuaca relatif 1.0x normal (sesuai Bagian 7 dokumen)
    WEATHER_PREDATOR_PARAMS = {
        "harimau": {
            "clear":   {"los": 1.00, "scent": 1.00, "spd_patrol": 1.00, "spd_ambush": 1.00, "sound_rad": 1.00},
            "rain":    {"los": 0.65, "scent": 0.45, "spd_patrol": 0.90, "spd_ambush": 1.00, "sound_rad": 0.65},
            "fog":     {"los": 0.40, "scent": 0.85, "spd_patrol": 0.95, "spd_ambush": 1.10, "sound_rad": 0.80},
            "drought": {"los": 1.25, "scent": 1.20, "spd_patrol": 1.10, "spd_ambush": 1.15, "sound_rad": 1.20},
        },
        "anjing_liar": {
            "clear":   {"los": 1.00, "scent": 1.00, "spd_patrol": 1.00, "spd_ambush": 1.00, "sound_rad": 1.00},
            "rain":    {"los": 0.70, "scent": 0.50, "spd_patrol": 0.85, "spd_ambush": 0.95, "sound_rad": 0.70},
            "fog":     {"los": 0.50, "scent": 0.90, "spd_patrol": 1.00, "spd_ambush": 1.05, "sound_rad": 0.85},
            "drought": {"los": 1.20, "scent": 1.25, "spd_patrol": 1.15, "spd_ambush": 1.20, "sound_rad": 1.15},
        },
        "buaya": {
            "clear":   {"los": 1.00, "scent": 1.00, "spd_patrol": 1.00, "spd_ambush": 1.00, "sound_rad": 1.00},
            "rain":    {"los": 0.60, "scent": 1.30, "spd_patrol": 1.25, "spd_ambush": 0.70, "sound_rad": 0.65},
            "fog":     {"los": 0.50, "scent": 1.00, "spd_patrol": 1.00, "spd_ambush": 0.80, "sound_rad": 0.80},
            "drought": {"los": 1.20, "scent": 1.15, "spd_patrol": 0.95, "spd_ambush": 0.85, "sound_rad": 1.05},
        },
        "komodo": {
            "clear":   {"los": 1.00, "scent": 1.00, "spd_patrol": 1.00, "spd_ambush": 1.00, "sound_rad": 1.00},
            "rain":    {"los": 0.70, "scent": 0.65, "spd_patrol": 0.80, "spd_ambush": 0.90, "sound_rad": 0.70},
            "fog":     {"los": 0.55, "scent": 1.20, "spd_patrol": 0.95, "spd_ambush": 1.05, "sound_rad": 0.85},
            "drought": {"los": 1.20, "scent": 1.30, "spd_patrol": 1.15, "spd_ambush": 1.20, "sound_rad": 1.15},
        },
    }

    class PredatorUnit:
        def __init__(self, uid, species, label, pos, home_sector):
            self.uid = uid
            self.species = species
            self.label = label
            self.pos = pos                # (col, row)
            self.home_sector = home_sector
            self.state = "PATROL"
            self.hunt_pressure = 0
            self.target_pos = None

        def effective_detection(self, weather, canopy_mod=1.0, cover_mod=1.0, base_sense=0.5):
            params = WEATHER_PREDATOR_PARAMS.get(self.species, {}).get(weather, {})
            w_mult = (params.get("los", 1.0) + params.get("scent", 1.0) + params.get("sound_rad", 1.0)) / 3.0
            return round(base_sense * w_mult * canopy_mod * cover_mod, 3)

        def step_ai(self, player_pos, player_noise, weather, has_blood_scent=False, deterrent_used=None):
            # Alat pengusir non-letal mematahkan line-of-sight / memecah bau
            if deterrent_used in ("flare", "strobe", "smoke", "decoy"):
                if self.state in ("STALK", "AMBUSH"):
                    self.state = "INVESTIGATE" if deterrent_used == "decoy" else "PATROL"
                    return f"{self.label} teralihkan oleh {deterrent_used} -> {self.state}"

            params = WEATHER_PREDATOR_PARAMS.get(self.species, {}).get(weather, {})
            sound_rad = params.get("sound_rad", 1.0)
            scent_mult = params.get("scent", 1.0)

            dist = abs(self.pos[0] - player_pos[0]) + abs(self.pos[1] - player_pos[1])
            effective_noise = player_noise * sound_rad
            scent_trigger = has_blood_scent and (scent_mult >= 0.9)

            if self.hunt_pressure >= 5:
                self.state = "MIGRATE"

            if self.state == "PATROL":
                if dist <= 2 and (effective_noise >= 0.55 or scent_trigger):
                    self.state = "INVESTIGATE"
                    self.target_pos = player_pos
                else:
                    self._wander()

            elif self.state == "INVESTIGATE":
                if dist <= 1 and (effective_noise >= 0.45 or scent_trigger):
                    self.state = "STALK"
                    self.target_pos = player_pos
                elif dist > 3 and effective_noise < 0.25:
                    self.state = "PATROL"
                else:
                    self._move_toward(player_pos)

            elif self.state == "STALK":
                if dist == 0:
                    self.state = "AMBUSH"
                elif dist > 4 and not scent_trigger:
                    self.state = "INVESTIGATE"
                else:
                    self._move_toward(player_pos)

            elif self.state == "AMBUSH":
                if dist >= 2:
                    self.state = "STALK"

            elif self.state == "MIGRATE":
                self._wander()
                if random.random() < 0.25:
                    self.hunt_pressure = max(0, self.hunt_pressure - 2)
                    self.state = "PATROL"

            return f"{self.label} @ {self._code()} [{self.state}] (jarak {dist})"

        def _move_toward(self, target):
            c, r = self.pos
            tc, tr = target
            if abs(tc - c) >= abs(tr - r):
                c += 1 if tc > c else (-1 if tc < c else 0)
            else:
                r += 1 if tr > r else (-1 if tr < r else 0)
            self.pos = (max(0, min(7, c)), max(0, min(7, r)))

        def _wander(self):
            c, r = self.pos
            dc, dr = random.choice([(1,0), (-1,0), (0,1), (0,-1), (0,0)])
            self.pos = (max(0, min(7, c + dc)), max(0, min(7, r + dr)))

        def _code(self):
            cols = "ABCDEFGH"
            return f"{cols[self.pos[0]]}{self.pos[1] + 1}"

default predators = [
    PredatorUnit("p1", "harimau",     "Harimau / Macan", (1, 2), "Sektor A"),
    PredatorUnit("p2", "anjing_liar", "Pack Anjing Liar", (2, 3), "Sektor B"),
    PredatorUnit("p3", "buaya",       "Buaya Muara",     (4, 3), "Sektor D"),
    PredatorUnit("p4", "komodo",      "Komodo / Biawak",   (6, 1), "Sektor F"),
]

init python:
    def tick_predators(player_pos, player_noise, weather, has_blood_scent=False, deterrent=None):
        logs = []
        for p in predators:
            logs.append(p.step_ai(player_pos, player_noise, weather, has_blood_scent=has_blood_scent, deterrent_used=deterrent))
        return " | ".join(logs)
