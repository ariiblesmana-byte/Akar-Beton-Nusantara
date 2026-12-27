# ============================================================
# AKAR & BETON: NUSANTARA - Sistem Pergerakan Fisik & Permukaan
# Letakkan file ini di: game/gerakan_fisika.rpy
# ============================================================

init python:
    import math

    MOVEMENT_MODES = {
        "crawl":  {"label": "Merangkak",  "speed": 0.35, "stamina_delta":   6.0, "noise": 0.08, "height": 0.7},
        "crouch": {"label": "Jongkok",    "speed": 0.60, "stamina_delta":   8.5, "noise": 0.15, "height": 1.2},
        "walk":   {"label": "Jalan",      "speed": 1.00, "stamina_delta":   4.8, "noise": 0.30, "height": 1.8},
        "jog":    {"label": "Lari Cepat", "speed": 1.35, "stamina_delta":  -6.0, "noise": 0.60, "height": 1.8},
        "sprint": {"label": "Sprint",     "speed": 1.75, "stamina_delta": -22.0, "noise": 1.00, "height": 1.8},
        "wade":   {"label": "Mengarungi", "speed": 0.55, "stamina_delta":  -8.4, "noise": 0.75, "height": 1.4},
    }

    SURFACE_MODIFIERS = {
        "dry_asphalt": {"label": "Aspal Kering", "speed_mult": 1.00, "friction": 12.0, "noise_mult": 1.00, "color": "#475569"},
        "wet_moss":    {"label": "Lumut Basah",  "speed_mult": 0.85, "friction":  4.5, "noise_mult": 0.85, "color": "#3F6212"},
        "mud":         {"label": "Lumpur Muara", "speed_mult": 0.65, "friction":  6.0, "noise_mult": 1.15, "color": "#78350F"},
        "water":       {"label": "Air / Banjir", "speed_mult": 0.55, "friction":  3.5, "noise_mult": 1.30, "color": "#0369A1"},
    }

    WEATHER_NOISE_MULT = {
        "clear":   1.00,
        "rain":    0.65,
        "fog":     0.80,
        "drought": 1.20,
    }

    class PlayerMovementState:
        def __init__(self):
            self.max_stamina = 100.0
            self.stamina = 100.0
            self.carry_weight_ratio = 0.50   # <=0.75 Green, <=1.0 Yellow, >1.0 Red
            self.has_leg_injury = False
            self.is_carrying_body = False
            self.stance_override = None      # None, "crouch", "crawl"
            self.surface = "dry_asphalt"
            self.weather = "clear"
            self.current_mode = "walk"
            self.noise_level = 0.0
            self.grid_pos = (3, 3)           # D4 (0-indexed: col 3, row 3)

        def weight_zone(self):
            if self.carry_weight_ratio <= 0.75:
                return "green"
            elif self.carry_weight_ratio <= 1.0:
                return "yellow"
            return "red"

        def weight_zone_color(self):
            z = self.weight_zone()
            if z == "green":
                return "#4CAF50"
            elif z == "yellow":
                return "#FFC107"
            return "#F44336"

        def resolve_mode(self, wants_sprint=False, wants_jog=False):
            zone = self.weight_zone()

            if self.surface == "water":
                self.current_mode = "wade"
            elif self.stance_override == "crawl" or zone == "red":
                self.current_mode = "crawl"
            elif self.stance_override == "crouch":
                self.current_mode = "crouch"
            elif wants_sprint and zone == "green" and not self.has_leg_injury and not self.is_carrying_body and self.stamina > 5.0:
                self.current_mode = "sprint"
            elif wants_jog and zone != "red" and self.stamina > 2.0:
                self.current_mode = "jog"
            else:
                self.current_mode = "walk"

            return self.current_mode

        def effective_speed(self, base_walk_speed=2.6):
            mode_data = MOVEMENT_MODES[self.current_mode]
            surf_data = SURFACE_MODIFIERS[self.surface]

            speed = base_walk_speed * mode_data["speed"] * surf_data["speed_mult"]
            if self.has_leg_injury:
                speed *= 0.70
            if self.is_carrying_body:
                speed *= 0.60
            return round(speed, 2)

        def step_traversal(self, distance_m=100.0, wants_sprint=False, wants_jog=False):
            mode = self.resolve_mode(wants_sprint=wants_sprint, wants_jog=wants_jog)
            mode_data = MOVEMENT_MODES[mode]
            surf_data = SURFACE_MODIFIERS[self.surface]
            weather_mult = WEATHER_NOISE_MULT.get(self.weather, 1.0)

            speed = max(0.3, self.effective_speed())
            duration_sec = distance_m / speed

            # Update stamina
            delta = mode_data["stamina_delta"] * (duration_sec / 10.0)
            if self.has_leg_injury and delta < 0:
                delta *= 1.25
            self.stamina = max(0.0, min(self.max_stamina, self.stamina + delta))

            # Update noise untuk AI predator (PATROL / INVESTIGATE)
            raw_noise = mode_data["noise"] * surf_data["noise_mult"] * weather_mult
            if self.is_carrying_body:
                raw_noise *= 1.20
            self.noise_level = round(min(1.5, raw_noise), 2)

            # Risiko terpeleset di lumut basah saat sprint/jog
            slip_chance = 0.0
            if self.surface == "wet_moss" and mode in ("sprint", "jog"):
                slip_chance = 0.25 if mode == "sprint" else 0.10

            return {
                "mode": mode,
                "duration_sec": round(duration_sec, 1),
                "noise": self.noise_level,
                "slip_chance": slip_chance,
                "stamina": round(self.stamina, 1),
            }

        def grid_code(self):
            cols = "ABCDEFGH"
            c, r = self.grid_pos
            return "{}{}".format(cols[c], r + 1)

default player_state = PlayerMovementState()
