# ============================================================
# AKAR & BETON: NUSANTARA - Trauma Medis, Triage & Evakuasi
# Letakkan file ini di: game/medis_triage.rpy
# ============================================================

init python:
    EVAC_MODES = {
        "drag":     {"label": "Drag",             "speed_mult": 0.45, "needs_two": False, "clear_ok": True},
        "papah":    {"label": "Papah",            "speed_mult": 0.65, "needs_two": False, "clear_ok": True},
        "fireman":  {"label": "Fireman's Carry",  "speed_mult": 0.70, "needs_two": False, "clear_ok": False},
        "litter":   {"label": "Tandu / Litter",   "speed_mult": 0.80, "needs_two": True,  "clear_ok": False},
    }

    class TraumaState:
        def __init__(self):
            self.arterial_bleed = False
            self.tourniquet_time_sec = None
            self.fracture = False
            self.concussion = False
            self.hypothermia = False
            self.poisoned = False

        def apply_tourniquet(self, elapsed_sec):
            self.arterial_bleed = False
            self.tourniquet_time_sec = elapsed_sec

        def has_active_bleed(self):
            return self.arterial_bleed

default trauma_state = TraumaState()
